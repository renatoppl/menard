"""Tests for tools/batch_voices.py. The Gemini client is always mocked: no network, no cost."""
import base64, csv, datetime as dt, io, json, pathlib, struct, sys, types as pytypes
from unittest import mock

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import batch_voices as bv  # noqa: E402


def wav(n=480):
    pcm = b"\x01\x00" * n
    return bv.wav_header(len(pcm), 24000) + pcm


@pytest.fixture
def ws(tmp_path):
    inp = tmp_path / "voices.csv"
    inp.write_text("id,voice,style,text\n"
                   "A,Charon,\"warm, amused\",Bonjour ! <sigh> Ah oui.\n"
                   "B,,,Un deux trois quatre cinq six.\n"
                   "C,voice_abc123,,Il pleut.\n", encoding="utf-8")
    out, state = tmp_path / "out", tmp_path / "state"
    out.mkdir()
    return pytypes.SimpleNamespace(dir=tmp_path, inp=inp, out=out, state=state)


def run(ws, *args):
    return bv.main(["--state-dir", str(ws.state), *args])


def prepare(ws, *extra):
    return run(ws, "prepare", "--input", str(ws.inp), "--out-dir", str(ws.out), "--no-skip-game", *extra)


def lines(ws):
    return [json.loads(l) for l in (ws.state / "voice_requests.jsonl").read_text().splitlines()]


# ---------------------------------------------------------------- prepare
def test_prepare_schema(ws, capsys):
    assert prepare(ws) == 0
    a, b, c = lines(ws)
    assert [x["key"] for x in (a, b, c)] == ["A", "B", "C"]
    for x in (a, b, c):
        assert set(x) == {"key", "request"}
        assert set(x["request"]) == {"contents", "generationConfig"}
        assert x["request"]["generationConfig"]["responseModalities"] == ["AUDIO"]
        assert x["request"]["contents"][0]["role"] == "user"
    part = a["request"]["contents"][0]["parts"][0]
    assert part == {"text": "Bonjour ! <sigh> Ah oui.", "speechMetadata": {"style": "warm, amused"}}  # style not in text
    assert a["request"]["generationConfig"]["speechConfig"] == {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}},
                                                                "languageCode": "fr-FR"}  # French pinned by default
    assert b["request"]["contents"][0]["parts"][0] == {"text": "Un deux trois quatre cinq six."}  # no empty metadata
    assert b["request"]["generationConfig"]["speechConfig"]["voiceConfig"]["prebuiltVoiceConfig"]["voiceName"] == "Kore"
    assert c["request"]["generationConfig"]["speechConfig"] == {"voiceConfig": {"voice": "voice_abc123"}, "languageCode": "fr-FR"}
    out = capsys.readouterr().out
    assert "3 clip(s), 12 words" in out  # the <sigh> tag is not counted


def test_language_option_and_column(ws):
    ws.inp.write_text("id,voice,style,text,language\nA,,,hello,en-US\nB,,,bonjour,\n")
    prepare(ws, "--language", "fr-BE")
    a, b = (x["request"]["generationConfig"]["speechConfig"] for x in lines(ws))
    assert a["languageCode"] == "en-US" and b["languageCode"] == "fr-BE"
    (ws.state / "voice_requests.jsonl").unlink()
    prepare(ws, "--language", "")
    assert lines(ws)[1]["request"]["generationConfig"]["speechConfig"].get("languageCode") is None  # '' = auto-detect


def test_estimate_and_price_change():
    texts = ["mot " * 150]  # 1 minute
    assert bv.estimate("gemini-3.8-flash-tts", texts, dt.date(2026, 12, 31)) == pytest.approx(0.00675)
    assert bv.estimate("gemini-3.8-flash-lite-tts", texts, dt.date(2026, 12, 31)) == pytest.approx(0.0045)
    assert bv.estimate("gemini-3.8-flash-tts", texts, dt.date(2027, 1, 1)) == pytest.approx(0.0135)
    assert "double" in bv.price_note(dt.date(2026, 11, 1))


def test_prepare_default_limit_is_5(ws):
    ws.inp.write_text("id,voice,style,text\n" + "".join(f"P{i},,,mot {i}\n" for i in range(9)))
    prepare(ws)
    assert len(lines(ws)) == 5


def test_prepare_skips_existing_and_pending(ws):
    (ws.out / "A.wav").write_bytes(wav())
    ws.state.mkdir()
    (ws.state / "voice_jobs.json").write_text(json.dumps([{"name": "batches/x", "keys": ["B"], "state": "JOB_STATE_RUNNING"}]))
    prepare(ws)
    assert [x["key"] for x in lines(ws)] == ["C"]


def test_prepare_makes_no_api_call(ws):
    with mock.patch.object(bv, "get_client", side_effect=AssertionError("no API in prepare")):
        assert prepare(ws) == 0


def test_bad_id_rejected(ws):
    ws.inp.write_text("id,voice,style,text\nbad id!,,,x\n")
    with pytest.raises(SystemExit):
        prepare(ws)


def test_example_and_game_csv(tmp_path):
    for inp in (ROOT / "tools/voices.example.csv", ROOT / "audio/voices.csv"):
        if not inp.exists():
            continue
        jl = tmp_path / f"{inp.stem}.jsonl"
        bv.main(["--state-dir", str(tmp_path), "prepare", "--input", str(inp), "--out-dir", str(tmp_path / "o"),
                 "--no-skip-game", "--jsonl", str(jl), "--limit", "3"])
        for l in jl.read_text().splitlines():
            d = json.loads(l)
            assert bv.KEY_RE.match(d["key"])
            assert "speechConfig" in d["request"]["generationConfig"]


# ---------------------------------------------------------------- submit
def fake_client():
    c = mock.MagicMock()
    c.files.upload.return_value = pytypes.SimpleNamespace(name="files/up1")
    c.batches.create.return_value = pytypes.SimpleNamespace(name="batches/job1", state=pytypes.SimpleNamespace(name="JOB_STATE_PENDING"))
    return c


def submit(ws, client, *extra):
    a = bv.parser().parse_args(["--state-dir", str(ws.state), "submit", "--out-dir", str(ws.out), *extra])
    a.jsonl = str(ws.state / "voice_requests.jsonl")
    return bv.cmd_submit(a, client=client)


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
    assert c.batches.create.call_args.kwargs["model"] == "gemini-3.8-flash-tts"
    assert c.batches.create.call_args.kwargs["src"] == "files/up1"
    job = json.loads((ws.state / "voice_jobs.json").read_text())[0]
    assert job["name"] == "batches/job1" and job["keys"] == ["A", "B", "C"] and job["estimated_cost"] > 0
    with pytest.raises(SystemExit):
        submit(ws, c, "--yes")
    assert c.batches.create.call_count == 1


def test_submit_max_cost(ws):
    prepare(ws)
    c = fake_client()
    with pytest.raises(SystemExit):
        submit(ws, c, "--yes", "--max-cost", "0.000001")
    c.files.upload.assert_not_called()


# ---------------------------------------------------------------- list-voices / status / download
def test_list_voices(capsys):
    c = mock.MagicMock()
    v = lambda **kw: pytypes.SimpleNamespace(**{"id": None, "display_name": None, "type": None, "gender": None,
                                                "accent": None, "description": None, **kw})
    c.voices.list.side_effect = [pytypes.SimpleNamespace(voices=[v(id="Kore", type="prebuilt", gender="female")], next_page_token="p2"),
                                 pytypes.SimpleNamespace(voices=[v(id="voice_x1", type="custom", description="warm")], next_page_token=None)]
    a = bv.parser().parse_args(["list-voices"])
    assert bv.cmd_list_voices(a, client=c) == 0
    out = capsys.readouterr().out
    assert "Kore" in out and "voice_x1" in out and "2 voice(s)" in out
    assert c.voices.list.call_args_list[1].kwargs["page_token"] == "p2"


def done_job(state="JOB_STATE_SUCCEEDED"):
    return pytypes.SimpleNamespace(name="batches/job1", state=pytypes.SimpleNamespace(name=state),
                                   dest=pytypes.SimpleNamespace(file_name="files/res1"))


def b64(x):
    return base64.b64encode(x).decode()


def results():
    usage = {"promptTokenCount": 20, "candidatesTokenCount": 75,
             "candidatesTokensDetails": [{"modality": "AUDIO", "tokenCount": 75}]}  # 3 s of audio
    good = {"key": "A", "response": {"usageMetadata": usage, "candidates": [{"content": {"parts": [
        {"inlineData": {"mimeType": "audio/wav", "data": b64(wav())}}]}}]}}
    pcm = {"key": "B", "response": {"candidates": [{"content": {"parts": [
        {"inlineData": {"mimeType": "audio/L16;codec=pcm;rate=24000", "data": b64(b"\x02\x00" * 100)}}]}}]}}
    empty = {"key": "C", "response": {"candidates": [{"finishReason": "OTHER", "content": {"parts": []}}]}}
    err = {"key": "D", "error": {"code": 400, "message": "bad"}}
    return ("\n".join(json.dumps(x) for x in (good, pcm, empty, err)) + "\n").encode()


def test_status(ws, capsys):
    ws.state.mkdir()
    (ws.state / "voice_jobs.json").write_text(json.dumps([{"name": "batches/job1", "keys": ["A"]}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job("JOB_STATE_RUNNING")
    a = bv.parser().parse_args(["--state-dir", str(ws.state), "status"])
    assert bv.cmd_status(a, client=c) == 0
    assert "JOB_STATE_RUNNING" in capsys.readouterr().out


def test_download_saves_wav_wraps_pcm_and_logs(ws):
    ws.state.mkdir()
    (ws.state / "voice_jobs.json").write_text(json.dumps([{"name": "batches/job1", "keys": list("ABCD"),
                                                           "model": "gemini-3.8-flash-tts", "out_dir": str(ws.out)}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job()
    c.files.download.return_value = results()
    a = bv.parser().parse_args(["--state-dir", str(ws.state), "download", "--out-dir", str(ws.out)])
    assert bv.cmd_download(a, client=c) == 1  # some failed
    assert (ws.out / "A.wav").read_bytes() == wav()  # complete WAV saved untouched
    b = (ws.out / "B.wav").read_bytes()
    assert b[:4] == b"RIFF" and struct.unpack("<I", b[24:28])[0] == 24000 and len(b) == 44 + 200  # PCM wrapped
    assert not (ws.out / "C.wav").exists() and not list(ws.out.glob("*.tmp"))
    log = (ws.state / "voice_errors.log").read_text()
    assert "C: no audio returned (reason: OTHER)" in log and "D: request failed" in log
    spend = list(csv.DictReader(open(ws.state / "voice_spend.csv")))
    assert float(spend[0]["cost_usd"]) == pytest.approx(3 / 60 * bv.rate_per_min("gemini-3.8-flash-tts") + 20 * 0.25 / 1e6)
    job = json.loads((ws.state / "voice_jobs.json").read_text())[0]
    assert job["downloaded"] and job["failed"] == ["C", "D"]


def test_download_not_ready(ws):
    ws.state.mkdir()
    (ws.state / "voice_jobs.json").write_text(json.dumps([{"name": "batches/job1"}]))
    c = mock.MagicMock()
    c.batches.get.return_value = done_job("JOB_STATE_PENDING")
    a = bv.parser().parse_args(["--state-dir", str(ws.state), "download"])
    assert bv.cmd_download(a, client=c) == 1
    c.files.download.assert_not_called()


def test_client_uses_v1beta(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with mock.patch("dotenv.load_dotenv"), mock.patch("google.genai.Client") as C:
        bv.get_client()
    assert C.call_args.kwargs["http_options"] == {"api_version": "v1beta"}
