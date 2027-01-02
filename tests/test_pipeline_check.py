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


# --- hard inputs that used to give a false "clean" ---------------------------------------------------------
HEAD = "id,stage,stage_entered,next_action,next_action_date\n"


def cli(data, *args, name="x.csv"):
    import contextlib, io, tempfile
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p = pathlib.Path(d) / "x.csv"
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        code = pc.main([str(p.parent / name), "--today", "2026-01-15", "--profile", str(p.parent / "none.md"), *args])
    return code, out.getvalue()


def test_a_next_action_in_the_past_is_overdue():
    assert pc.check([row(next_action_date="2025-06-01")], TODAY) == ["C-1: Prospect: next action overdue 228 days"]
    assert pc.check([row(next_action_date="2026-01-15")], TODAY) == []


def test_crm_closed_stages_are_skipped():
    for stage in ("Closed Won", "Closed Lost", "closedwon", "Closed - Lost", "OPTED-OUT", "opted_out"):
        assert pc.check([row(stage=stage, stage_entered="2025-01-14", next_action_date="")], TODAY) == [], stage
    assert pc.check([row(stage="Closing", next_action_date="")], TODAY)


def test_stage_entered_in_the_future_is_flagged():
    assert any("in the future" in p for p in pc.check([row(stage_entered="2026-02-14")], TODAY))


def test_no_rows_is_an_error_not_a_clean_pipeline():
    for data in ("", HEAD, "id;stage;stage_entered\nA;Sent;2026-01-14\n", HEAD + ",,,,\n"):
        code, out = cli(data)
        assert code == 2 and out.startswith("error: ") and "0 problems" not in out, out
    assert cli(HEAD, name="none.csv")[0] == 2


def test_only_closed_rows_is_said():
    code, out = cli(HEAD + "A,Closed Won,2025-01-14,,\n")
    assert code == 0 and "no open deal" in out, out


def test_excel_files_with_a_mark_are_read():
    for enc in ("utf-8-sig", "utf-16"):
        code, out = cli((HEAD + "A,Sent,2026-01-14,call,2026-01-16\n").encode(enc))
        assert code == 0 and "1 rows, 0 problems" in out, out


def test_wrong_today_and_stage_days_are_errors():
    good = HEAD + "A,Sent,2026-01-14,call,2026-01-16\n"
    assert cli(good, "--today", "15/01/2026")[0] == 2
    assert cli(good, "--stage-days", "Sent=soon")[0] == 2


# Found in the script sweep of 2 January 2027. This failed before v0.5.4.
def test_a_limit_for_a_stage_that_is_not_there_is_named():
    text = HEAD + "A,Draft written,2026-01-01,call,2026-01-16\n"
    code, out = cli(text, "--stage-days", "Draft writen=30,Sent=9", "--today", "2026-01-15")[:2]
    assert code == 1 and "no open deal in the stage draft writen, sent" in out, out
    code, out = cli(text, "--stage-days", "Draft written=30", "--today", "2026-01-15")[:2]
    assert code == 0 and "no open deal in the stage" not in out, out
