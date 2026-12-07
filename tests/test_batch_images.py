"""Tests for tools/batch_images.py. The Gemini client is always mocked: no network, no cost."""
import base64, csv, io, json, pathlib, sys, types as pytypes
from unittest import mock

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import batch_images as bi  # noqa: E402

PNG = bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010806000000"
                    "1f15c4890000000d49444154789c6360f8cfc0f01f0005fe02fea7d6a4d00000000049454e44ae426082")


@pytest.fixture
def ws(tmp_path):
    (tmp_path / "ref.png").write_bytes(PNG)
    inp = tmp_path / "prompts.csv"
    inp.write_text("id,prompt,refs,aspect_ratio,size\n"
                   "A,first prompt,ref.png,3:4,\n"
                   "B,second prompt,,,4K\n"
                   "C,third prompt,,,\n", encoding="utf-8")
    out, state = tmp_path / "out", tmp_path / "state"
    out.mkdir()
    return pytypes.SimpleNamespace(dir=tmp_path, inp=inp, out=out, state=state)


def run(ws, *args):
    return bi.main(["--state-dir", str(ws.state), *args])


def prepare(ws, *extra):
    return run(ws, "prepare", "--input", str(ws.inp), "--out-dir", str(ws.out), *extra)


def lines(ws):
    return [json.loads(l) for l in (ws.state / "requests.jsonl").read_text().splitlines()]


# ---------------------------------------------------------------- prepare
def test_prepare_schema(ws, capsys):
    assert prepare(ws) == 0
    rows = lines(ws)
    assert [r["key"] for r in rows] == ["A", "B", "C"]
    for r in rows:
        assert set(r) == {"key", "request"}
        req = r["request"]
        assert set(req) == {"contents", "generationConfig"}
        assert req["generationConfig"]["responseModalities"] == ["IMAGE"]
        assert set(req["generationConfig"]["imageConfig"]) == {"aspectRatio", "imageSize"}
        assert req["contents"][0]["role"] == "user"
        assert req["contents"][0]["parts"][-1]["text"]
    a, b, c = (r["request"] for r in rows)
    assert a["generationConfig"]["imageConfig"] == {"aspectRatio": "3:4", "imageSize": "2K"}
    assert b["generationConfig"]["imageConfig"] == {"aspectRatio": "16:9", "imageSize": "4K"}
    ref = a["contents"][0]["parts"][0]["inlineData"]
    assert ref["mimeType"] == "image/png" and base64.b64decode(ref["data"]) == PNG
    out = capsys.readouterr().out
    assert "3 image(s)" in out and "$0.254" in out  # 0.067 + 0.12 + 0.067 + one ref (~0.0003)


def test_prepare_default_limit_is_5(ws):
    ws.inp.write_text("id,prompt\n" + "".join(f"P{i},p{i}\n" for i in range(9)))
    prepare(ws)
    assert len(lines(ws)) == 5


def test_prepare_skips_existing_and_pending(ws):
    (ws.out / "A.png").write_bytes(PNG)
    ws.state.mkdir()
    (ws.state / "jobs.json").write_text(json.dumps([{"name": "batches/x", "keys": ["B"], "state": "JOB_STATE_RUNNING"}]))
    prepare(ws)
    assert [r["key"] for r in lines(ws)] == ["C"]


def test_prepare_variants_and_ids(ws):
    (ws.out / "A_v1.png").write_bytes(PNG)
    (ws.out / "A_v2.png").write_bytes(PNG)
    prepare(ws, "--ids", "A", "--variants", "2")
    assert [r["key"] for r in lines(ws)] == ["A_v3", "A_v4"]


def test_prepare_missing_ref_is_skipped(ws, capsys):
    ws.inp.write_text("id,prompt,refs\nA,p,nope.png\nB,p,\n")
    prepare(ws)
    assert [r["key"] for r in lines(ws)] == ["B"]
    assert "missing reference" in capsys.readouterr().out


@pytest.mark.parametrize("bad", ["2k", "3K", "1080p"])
def test_size_must_be_uppercase_k(ws, bad):
    with pytest.raises(SystemExit):
        prepare(ws, "--size", bad)


def test_bad_aspect_in_row(ws):
    ws.inp.write_text("id,prompt,aspect_ratio\nA,p,7:3\n")
    with pytest.raises(SystemExit):
        prepare(ws)


def test_prepare_makes_no_api_call(ws):
    with mock.patch.object(bi, "get_client", side_effect=AssertionError("no API in prepare")):
        assert prepare(ws) == 0


def test_example_csv_and_game_jobs(tmp_path):
    for inp in (ROOT / "tools/prompts.example.csv", ROOT / "art/jobs.jsonl"):
        jl = tmp_path / f"{inp.stem}.jsonl"
        bi.main(["--state-dir", str(tmp_path), "prepare", "--input", str(inp), "--out-dir", str(tmp_path / "o"),
                 "--jsonl", str(jl), "--limit", "3"])
        for l in jl.read_text().splitlines():
            d = json.loads(l)
            assert bi.KEY_RE.match(d["key"])
            assert d["request"]["generationConfig"]["imageConfig"]["imageSize"] in bi.SIZES


# ---------------------------------------------------------------- submit
def fake_client():
    c = mock.MagicMock()
    c.files.upload.return_value = pytypes.SimpleNamespace(name="files/up1")
    c.batches.create.return_value = pytypes.SimpleNamespace(name="batches/job1", state=pytypes.SimpleNamespace(name="JOB_STATE_PENDING"))
    return c


def submit(ws, client, *extra):
    a = bi.parser().parse_args(["--state-dir", str(ws.state), "submit", "--out-dir", str(ws.out), *extra])
    a.jsonl = str(ws.state / "requests.jsonl")
    return bi.cmd_submit(a, client=client)


def test_submit_needs_yes(ws):
    prepare(ws)
    c = fake_client()
    with mock.patch("sys.stdin", io.StringIO("")), pytest.raises(SystemExit):
        submit(ws, c)
    c.files.upload.assert_not_called()


def test_submit_records_job_and_refuses_duplicate(ws):
    prepare(ws)
    c = fake_client()
    assert submit(ws, c, "--yes") == 0
    c.batches.create.assert_called_once()
    assert c.batches.create.call_args.kwargs["model"] == "gemini-3-pro-image"
    assert c.batches.create.call_args.kwargs["src"] == "files/up1"
    job = json.loads((ws.state / "jobs.json").read_text())[0]
    assert job["name"] == "batches/job1" and job["keys"] == ["A", "B", "C"] and job["count"] == 3
    with pytest.raises(SystemExit):
        submit(ws, c, "--yes")
    assert c.batches.create.call_count == 1


def test_submit_max_cost(ws):
    prepare(ws)
    c = fake_client()
    with pytest.raises(SystemExit):
        submit(ws, c, "--yes", "--max-cost", "0.10")
    c.files.upload.assert_not_called()


# ---------------------------------------------------------------- status / download
def done_job(state="JOB_STATE_SUCCEEDED"):
    return pytypes.SimpleNamespace(name="batches/job1", state=pytypes.SimpleNamespace(name=state),
                                   dest=pytypes.SimpleNamespace(file_name="files/res1"))


def b64(x):
    return base64.b64encode(x).decode()


USAGE = {"promptTokenCount": 1200, "candidatesTokenCount": 1120, "thoughtsTokenCount": 300,
         "candidatesTokensDetails": [{"modality": "IMAGE", "tokenCount": 1120}]}


def results():
    good = {"key": "A", "response": {"usageMetadata": USAGE, "candidates": [{"content": {"parts": [
        {"thought": True, "inlineData": {"mimeType": "image/png", "data": b64(b"thought-draft")}},
        {"thought": True, "text": "thinking..."},
        {"inlineData": {"mimeType": "image/png", "data": b64(PNG)}}]}}]}}
    two = {"key": "B", "response": {"candidates": [{"content": {"parts": [
        {"inlineData": {"mimeType": "image/png", "data": b64(b"first")}},
        {"inlineData": {"mimeType": "image/png", "data": b64(PNG)}}]}}]}}
    blocked = {"key": "C", "response": {"candidates": [{"finishReason": "IMAGE_SAFETY", "content": {"parts": [{"text": "sorry"}]}}]}}
    err = {"key": "D", "error": {"code": 400, "message": "bad"}}
    return ("\n".join(json.dumps(x) for x in (good, two, blocked, err)) + "\n").encode()


def test_status(ws, capsys):
    ws.state.mkdir()
    (ws.state / "jobs.json").write_text(json.dumps([{"name": "batches/job1", "keys": ["A"]}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job("JOB_STATE_RUNNING")
    a = bi.parser().parse_args(["--state-dir", str(ws.state), "status"])
    assert bi.cmd_status(a, client=c) == 0
    assert "JOB_STATE_RUNNING" in capsys.readouterr().out
    assert json.loads((ws.state / "jobs.json").read_text())[0]["state"] == "JOB_STATE_RUNNING"


def test_download_filters_thoughts_and_logs(ws, capsys):
    ws.state.mkdir()
    (ws.state / "jobs.json").write_text(json.dumps([{"name": "batches/job1", "keys": list("ABCD"), "model": "gemini-3-pro-image",
                                                     "out_dir": str(ws.out), "estimated_cost": 0.27}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job()
    c.files.download.return_value = results()
    a = bi.parser().parse_args(["--state-dir", str(ws.state), "download", "--out-dir", str(ws.out)])
    assert bi.cmd_download(a, client=c) == 1  # some requests failed
    assert (ws.out / "A.png").read_bytes() == PNG  # final image, not the thought draft
    assert (ws.out / "B.png").read_bytes() == PNG  # last of several non-thought images
    assert not (ws.out / "C.png").exists() and not (ws.out / "D.png").exists()
    log = (ws.state / "errors.log").read_text()
    assert "B: 2 non-thought images" in log and "C: no image returned (reason: IMAGE_SAFETY" in log and "D: request failed" in log
    spend = list(csv.DictReader(open(ws.state / "spend.csv")))
    assert [r["key"] for r in spend] == list("ABCD")
    # 1200 in × $1/M + 300 thought × $6/M + 1120 image × $60/M
    assert float(spend[0]["cost_usd"]) == pytest.approx(0.0012 + 0.0018 + 0.0672, abs=1e-4)
    job = json.loads((ws.state / "jobs.json").read_text())[0]
    assert job["downloaded"] and job["failed"] == ["C", "D"]


def test_download_not_ready(ws):
    ws.state.mkdir()
    (ws.state / "jobs.json").write_text(json.dumps([{"name": "batches/job1"}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job("JOB_STATE_PENDING")
    a = bi.parser().parse_args(["--state-dir", str(ws.state), "download"])
    assert bi.cmd_download(a, client=c) == 1
    c.files.download.assert_not_called()
