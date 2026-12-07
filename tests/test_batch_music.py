"""Tests for tools/batch_music.py. client.interactions.create is always mocked: no network, no cost."""
import base64, io, json, pathlib, sys, types as pytypes
from unittest import mock

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import batch_music as bm  # noqa: E402

MP3 = b"ID3\x03\x00fake-mp3"


@pytest.fixture
def ws(tmp_path):
    inp = tmp_path / "music.csv"
    inp.write_text("id,model,prompt\n"
                   "theme,lyria-3.5,\"a theme, in D minor\"\n"
                   "clip,lyria-3-clip-preview,a short clip\n"
                   "plain,,default model\n", encoding="utf-8")
    out, state = tmp_path / "out", tmp_path / "state"
    out.mkdir()
    return pytypes.SimpleNamespace(dir=tmp_path, inp=inp, out=out, state=state)


def args(ws, cmd, *extra):
    return bm.parser().parse_args(["--state-dir", str(ws.state), cmd, "--input", str(ws.inp), "--out-dir", str(ws.out), *extra])


def interaction(data=MP3, mime="audio/mpeg", text=None, iid="int-1"):
    return pytypes.SimpleNamespace(id=iid, status="completed", output_text=text,
                                   output_audio=pytypes.SimpleNamespace(data=base64.b64encode(data).decode(), mime_type=mime))


def client(*results):
    c = mock.MagicMock()
    c.interactions.create.side_effect = list(results)
    return c


# ---------------------------------------------------------------- plan
def test_plan_cost_and_default_model(ws, capsys):
    assert bm.main(["--state-dir", str(ws.state), "plan", "--input", str(ws.inp), "--out-dir", str(ws.out)]) == 0
    out = capsys.readouterr().out
    assert "3 track(s)" in out and "$0.20" in out  # 0.08 + 0.04 + 0.08 (blank model → lyria-3.5)


def test_plan_takes_limit_and_resume(ws, capsys):
    (ws.out / "theme_take1.mp3").write_bytes(MP3)
    items = bm.make_plan(args(ws, "plan", "--takes", "2", "--limit", "10"))
    assert [(i, t) for i, t, *_ in items] == [("theme", 2), ("clip", 1), ("clip", 2), ("plain", 1), ("plain", 2)]
    assert bm.cost_of(items) == pytest.approx(0.08 + 0.04 * 2 + 0.08 * 2)
    items = bm.make_plan(args(ws, "plan", "--takes", "2"))
    assert len(items) == 3  # default --limit 3
    assert "skip (already on disk): theme_take1" in capsys.readouterr().out


def test_plan_wav_only_on_full_model(ws, capsys):
    items = bm.make_plan(args(ws, "plan", "--format", "wav"))
    assert {i: e for i, _, _, _, e in items} == {"theme": ".wav", "clip": ".mp3", "plain": ".wav"}
    assert "clip uses lyria-3-clip-preview, which only returns MP3" in capsys.readouterr().out


def test_plan_makes_no_api_call(ws):
    with mock.patch.object(bm, "get_client", side_effect=AssertionError("no API in plan")):
        assert bm.cmd_plan(args(ws, "plan")) == 0


def test_bad_model_rejected(ws):
    ws.inp.write_text("id,model,prompt\nx,lyria-9,p\n")
    with pytest.raises(SystemExit):
        bm.make_plan(args(ws, "plan"))


def test_example_csv_plans():
    a = bm.parser().parse_args(["plan", "--input", str(ROOT / "tools/music.example.csv"), "--out-dir", "/nonexistent"])
    items = bm.make_plan(a)
    assert {m for _, _, m, _, _ in items} == {"lyria-3.5", "lyria-3-clip-preview"}


# ---------------------------------------------------------------- run
def test_run_needs_yes(ws):
    c = client()
    with mock.patch("sys.stdin", io.StringIO("")), pytest.raises(SystemExit):
        bm.cmd_run(args(ws, "run"), client=c)
    c.interactions.create.assert_not_called()


def test_run_writes_files_manifest_and_text(ws):
    c = client(interaction(text="[Intro] accordion"), interaction(), interaction(b"RIFFwav", "audio/wav"))
    assert bm.cmd_run(args(ws, "run", "--yes", "--no-store", "--format", "wav"), client=c) == 0
    calls = c.interactions.create.call_args_list
    assert calls[0].kwargs == {"model": "lyria-3.5", "input": "a theme, in D minor",
                               "response_format": {"type": "audio", "mime_type": "audio/wav"}, "store": False}
    assert "response_format" not in calls[1].kwargs  # clip model: MP3
    assert (ws.out / "theme_take1.mp3").read_bytes() == MP3  # the API said mpeg: saved with the real extension
    assert (ws.out / "theme_take1.txt").read_text() == "[Intro] accordion"
    assert (ws.out / "clip_take1.mp3").exists() and (ws.out / "plain_take1.wav").read_bytes() == b"RIFFwav"
    assert not list(ws.out.glob("*.tmp"))
    recs = [json.loads(l) for l in (ws.state / "music_manifest.jsonl").read_text().splitlines()]
    assert [(r["id"], r["take"], r["cost_usd"]) for r in recs] == [("theme", 1, 0.08), ("clip", 1, 0.04), ("plain", 1, 0.08)]
    assert set(recs[0]) == {"id", "take", "model", "interaction_id", "file", "cost_usd", "timestamp"}
    # resumable: a second run has nothing left to do and calls nothing
    c2 = client()
    assert bm.cmd_run(args(ws, "run", "--yes"), client=c2) == 0
    c2.interactions.create.assert_not_called()


class Err(Exception):
    def __init__(self, code):
        super().__init__(f"{code} error")
        self.code = code


def test_retry_on_429_then_success(ws):
    c = client(Err(429), Err(503), interaction())
    sleeps = []
    it = bm.call_lyria(c, "lyria-3.5", "p", "mp3", None, sleep=sleeps.append)
    assert it.id == "int-1" and len(sleeps) == 2 and 2 <= sleeps[0] < 4 and 4 <= sleeps[1] < 6


def test_no_retry_on_400_and_error_logged(ws):
    ws.inp.write_text("id,model,prompt\nbad,lyria-3.5,p\n")
    c = client(Err(400))
    assert bm.cmd_run(args(ws, "run", "--yes"), client=c) == 1
    assert c.interactions.create.call_count == 1
    assert "bad_take1 [lyria-3.5]: Err: 400 error" in (ws.state / "music_errors.log").read_text()
    assert not (ws.state / "music_manifest.jsonl").exists()


def test_gives_up_after_4_retries():
    c = client(*[Err(500)] * 5)
    with pytest.raises(Err):
        bm.call_lyria(c, "lyria-3.5", "p", "mp3", None, sleep=lambda s: None)
    assert c.interactions.create.call_count == 5  # 1 try + 4 retries


def test_concurrency_bounds_and_max_cost(ws):
    with pytest.raises(SystemExit):
        bm.cmd_run(args(ws, "run", "--yes", "--concurrency", "4"), client=client())
    c = client()
    with pytest.raises(SystemExit):
        bm.cmd_run(args(ws, "run", "--yes", "--max-cost", "0.10"), client=c)
    c.interactions.create.assert_not_called()


def test_concurrent_run(ws):
    c = mock.MagicMock()
    c.interactions.create.side_effect = lambda **kw: interaction(iid=kw["input"])
    assert bm.cmd_run(args(ws, "run", "--yes", "--concurrency", "3", "--takes", "2", "--limit", "6"), client=c) == 0
    assert len(list(ws.out.glob("*_take*.mp3"))) == 6


def test_client_uses_v1beta(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with mock.patch("dotenv.load_dotenv"), mock.patch("google.genai.Client") as C:
        bm.get_client()
    assert C.call_args.kwargs["http_options"] == {"api_version": "v1beta"}  # Lyria 404s on the default version
