import datetime as dt
import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/head-of-sales-agent/scripts/pipeline_check.py"
spec = importlib.util.spec_from_file_location("pipeline_check", P)
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
TODAY = dt.date(2026, 1, 15)  # a Thursday


def row(**kw):
    base = {"id": "C-1", "stage": "Prospect", "stage_entered": "2026-01-14", "next_action": "research", "next_action_date": "2026-01-16"}
    base.update(kw)
    return base


def test_clean_row_passes():
    assert pc.check([row()], TODAY) == []


def test_missing_next_action_date():
    out = pc.check([row(next_action_date="")], TODAY)
    assert any("no dated next action" in p for p in out)


def test_stuck_past_limit_and_per_stage_override():
    r = row(stage="Approved", stage_entered="2026-01-01")
    assert any("stuck 14 days" in p for p in pc.check([r], TODAY))
    assert pc.check([r], TODAY, stage_days={"approved": 30}) == []


def test_engaged_without_meeting_counts_business_days():
    r = row(stage="Engaged", stage_entered="2026-01-12")  # Monday: 3 business days to Thursday
    assert any("no meeting booked 3 business days" in p for p in pc.check([r], TODAY))
    assert pc.check([dict(r, meeting_date="2026-01-16")], TODAY) == []


def test_closed_rows_skipped():
    assert pc.check([row(stage="Opted out", next_action_date="")], TODAY) == []


def test_cli_exit_codes(tmp=None):
    import tempfile, os, contextlib, io
    d = tempfile.mkdtemp()
    f = os.path.join(d, "x.csv")
    with open(f, "w") as h:
        h.write("ID,Stage,Stage_Entered,Next_Action_Date\nA,Prospect,2026-01-14,2026-01-16\nB,Sent,2026-01-14,\n")
    with contextlib.redirect_stdout(io.StringIO()):
        assert pc.main([f, "--today", "2026-01-15"]) == 1
