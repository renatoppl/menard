"""Tests for tools/check_voices.py (no network)."""
import json, pathlib, sys, types as pytypes
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_voices as cv  # noqa: E402

LINE = "Moi aussi, je vais à Bruxelles. Mon assistant, Jules, est à la gare."


def test_english_detected_but_names_and_cognates_ignored():
    v, ratio, foreign = cv.judge(LINE, "Moi aussi, I go to Brussels. My assistant Jules is at the gare.",
                                 ["I go to Brussels", "My assistant", "Jules", "gare"])
    assert v == "ENGLISH" and foreign == ["I go to Brussels", "My assistant"] and ratio < 0.85


def test_ok_with_accents_punctuation_and_tags():
    assert cv.judge("Il pleut. <short pause> Toujours. <sigh> Ah, la Belgique !", "il pleut, toujours ah la belgique", [])[0] == "OK"
    assert cv.judge("Il est onze heures dix.", "Il est 11 heures 10", [])[0] == "OK"
    assert cv.judge(LINE, LINE, ["Jules"])[0] == "OK"  # a name in the line is not "English"


def test_mismatch_on_repeated_or_missing_words():
    assert cv.judge("par terre", "par terre par terre par terre", [])[0] == "MISMATCH"
    assert cv.judge(LINE, "Moi aussi.", [])[0] == "MISMATCH"


def test_request_shape():
    req = cv.request(b"RIFF....")
    parts = req["contents"][0]["parts"]
    assert parts[0]["inlineData"]["mimeType"] == "audio/wav" and parts[1]["text"] == cv.PROMPT
    assert req["generationConfig"]["responseMimeType"] == "application/json"


def test_download_writes_verdicts(tmp_path, capsys):
    inp = tmp_path / "voices.csv"
    inp.write_text(f"id,voice,style,text\nA,,,\"{LINE}\"\nB,,,par terre\nC,,,bonjour\n", encoding="utf-8")
    (tmp_path / "voice_qa_jobs.json").write_text(json.dumps([{"name": "batches/q1", "input": str(inp)}]))
    resp = lambda t: {"usageMetadata": {"promptTokenCount": 200, "candidatesTokenCount": 40, "thoughtsTokenCount": 100},
                      "candidates": [{"content": {"parts": [{"text": json.dumps(t)}]}}]}
    lines = [{"key": "A", "response": resp({"transcript": "Moi aussi, I go to Brussels.", "non_french": ["I go to Brussels"]})},
             {"key": "B", "response": resp({"transcript": "par terre", "non_french": []})},
             {"key": "C", "error": {"code": 500}}]
    c = mock.MagicMock()
    c.batches.get.return_value = pytypes.SimpleNamespace(name="batches/q1", state=pytypes.SimpleNamespace(name="JOB_STATE_SUCCEEDED"),
                                                         dest=pytypes.SimpleNamespace(file_name="files/r"))
    c.files.download.return_value = ("\n".join(json.dumps(l) for l in lines)).encode()
    with mock.patch.object(cv.bv, "get_client", return_value=c):
        assert cv.main(["--state-dir", str(tmp_path), "download", "--input", str(inp)]) == 0
    rows = cv.Results(tmp_path).load()
    assert {k: r["verdict"] for k, r in rows.items()} == {"A": "ENGLISH", "B": "OK", "C": "ERROR"}
    cv.main(["--state-dir", str(tmp_path), "flagged"])
    assert capsys.readouterr().out.strip().splitlines()[-1] == "A,C"


def test_cli_options_parse():
    cv.parser().parse_args(["live", "--ids", "A", "--limit", "10"])
    cv.parser().parse_args(["prepare", "--limit", "3"])
    cv.parser().parse_args(["verify", "--ids", "A", "--force"])
