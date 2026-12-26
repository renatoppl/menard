"""Fair play, checked on the script files: every clue can be found, and the notebook can always be completed."""
import json, pathlib
import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASES = sorted((ROOT / "script").glob("case[0-9]*.json"))


def reachable(case):
    """Clues a player can collect: questions and objects first, then every "Montrer" reaction they open up."""
    inv, have = case["investigation"], set()
    have |= {st["clue"] for sc in case["scenes"] for st in sc["steps"] if st.get("clue")}
    have |= {a["clue"] for qs in inv["people"].values() for a in qs.values() if a.get("clue")}
    while True:
        n = len(have)
        for o in inv["objects"]:
            if not o.get("needs") or o["needs"] in have:
                have |= {o[k] for k in ("clue", "clueBack") if o.get(k)}
        for key, r in inv["show"].items():
            if key == "default" or not r.get("clue"): continue
            item, who = key.split(":")
            if item in have and case["clues"][item].get("showable") and who in inv["people"]: have.add(r["clue"])
        if len(have) == n: return have


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_every_clue_can_be_found(path):
    case = json.loads(path.read_text(encoding="utf-8")); have = reachable(case)
    assert set(case["clues"]) <= have, "clues nobody can find"
    for d in case["deductions"]:
        need = set(d["requires"]) | {i["hint"] for i in d["items"] if not i.get("hint", "SOUVENIR:").startswith("SOUVENIR:")}
        assert need <= have, f"{d['id']} can never be completed"


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_reactions_can_be_shown(path):
    """"Montrer" lists only the clues a person reacts to: each written reaction must be one the player can pick."""
    case = json.loads(path.read_text(encoding="utf-8"))
    for key in case["investigation"]["show"]:
        if key == "default": continue
        item, who = key.split(":")
        assert case["clues"][item].get("showable") and who in case["investigation"]["people"], key


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_gathering_never_asks_for_a_hidden_set(path):
    """A set hidden until the gathering opens can only be a bonus: nobody may need it to answer there."""
    case = json.loads(path.read_text(encoding="utf-8"))
    hidden = {d["id"] for d in case["deductions"] if d.get("hideUntilReady")}
    assert not hidden & set(case["reunion"]["requires"])
    assert all(d.get("bonus") for d in case["deductions"] if d["id"] in hidden), "a hidden set that is not a bonus"
