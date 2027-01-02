import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("will_i_make_it", ROOT / "skills/head-of-sales-agent/scripts/will_i_make_it.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
HEAD = "deal,created,stage,value,closed,source\n"
HISTORY = HEAD + "".join(f"W{k},2026-06-{k:02d},won,1000,2026-07-{k:02d},friend\n" for k in range(1, 6)) + \
    "".join(f"L{k},2026-06-{k:02d},lost,,2026-06-{k + 10:02d},cold\n" for k in range(1, 9))


def run(data, *args, target="3000", by="2027-03-31"):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p = pathlib.Path(tmp) / "deals.csv"
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        try:
            code = w.main([str(p), "--target", target, "--by", by, "--today", "2026-12-31", *args])
        except SystemExit as e:
            code = e.code
    return code, out.getvalue()


def test_empty_header_and_missing_column_stop():
    for data in ("", HEAD, "deal,created,stage\nA,2026-12-01,open\n", HEAD + ",,,,,\n"):
        code, out = run(data)
        assert code == 2 and "will_i_make_it:" in out, (data, out)
    assert run(HISTORY, target="lots")[0] == 2 and run(HISTORY, by="2026-01-01")[0] == 2


def test_one_row_gives_no_chance():
    code, out = run(HEAD + "A,2026-12-01,call done,500,,\n")
    assert code == 1 and "NO CHANCE GIVEN" in out and "A  500  30 days old" in out, out


def test_a_deal_older_than_any_win_counts_as_nothing():
    code, out = run(HISTORY + "Old,2026-07-01,proposal,\"9,000.00\",,\nNew,2026-12-21,proposal,1000,,\n")
    assert code == 0 and "LET GO or ask for a clear yes or no: Old (183 days)" in out and "9,000 counts as 0" in out, out
    # wins took 30 days, losses 10. New is 10 days old: 5 wins of 5 deals still open after 10 days, plus Old, still open: 5 of 6
    assert "5 of 6" in out, out


def test_open_deals_that_were_never_closed_make_the_chance_smaller():
    assert w.chance(10, 90, [30] * 5, [10] * 8, []) == (5, 5)
    assert w.chance(10, 90, [30] * 5, [10] * 8, [200, 150, 5]) == (5, 7)
    assert w.chance(10, 15, [30] * 5, [10] * 8, []) == (0, 5), "not enough time left"


def test_a_lost_deal_needs_no_value_and_a_won_one_does():
    code, out = run(HISTORY + "X,2026-06-01,Closed Won,,2026-07-01,\nY,2026-06-01,Closed Lost,,,\n")
    assert code == 1 and "X: no value" in out and "Y: lost, but the day it closed is missing" in out, out


def test_no_date_future_double_and_blank_stage_are_named():
    code, out = run(HISTORY + "A,soon,open,5,,\nB,2027-01-05,open,5,,\nW1,2026-12-01,open,5,,\nC,2026-12-01,,5,,\n")
    assert code == 1 and "A: no readable day" in out and "B: created in the future" in out and "W1: this name is there twice" in out and "C: no stage" in out, out


def test_numbers_and_quotes():
    for text, value in (("1,234.50", 1234.5), ("1.234,50", 1234.5), ("$900", 900), ("12,00,000", 1200000)):
        assert w.money(text) == value, text
    for bad in ("", "tbd", "1.2.3", "-5"):
        assert w.money(bad) is None, bad
    assert '"Big, Ltd"'.strip('"') in run(HISTORY + '"Big, Ltd",2026-12-21,trial,1000,,\n')[1]


def test_dates_two_ways_stop():
    data = HEAD + "A,03/04/2026,won,5,04/05/2026,\n"
    assert run(data)[0] == 2 and "--dates dmy" in run(data)[1]


def test_semicolons_and_excel_marks():
    assert run(HISTORY.replace(",", ";").encode("utf-16"))[0] == 0
    assert run(HISTORY.encode("utf-8-sig"))[0] == 0


def test_too_late_for_new_deals_and_source_with_nothing():
    out = run(HISTORY, by="2027-01-20")[1]
    assert "NEW DEALS COME TOO LATE" in out and "Nothing from cold yet" in out, out


def test_no_open_deals_is_zero_not_an_error():
    code, out = run(HISTORY)
    assert code == 0 and "about 0." in out and "under 1 in 100" in out, out


def test_example():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = w.main([str(ROOT / "examples/deals.csv"), "--target", "8000", "--by", "2027-03-31", "--today", "2026-12-31"])
    assert code == 0 and "6,700 counts as 0" in out.getvalue() and "about 13 new conversations" in out.getvalue(), out.getvalue()


# Found in the script sweep of 2 January 2027. This failed before v0.5.4.
def test_a_point_that_can_mean_thousands_is_not_read_as_a_decimal():
    assert w.money("1.500") is None and w.money("12.000 EUR") is None and w.money("0.500") == 0.5 and w.money("1.50") == 1.5 and w.money("1.234.567") is None
    code, out = run(HISTORY + "New,2026-12-21,trial,1.500,,\n")
    assert code == 1 and "New: the value 1.500 cannot be read for sure" in out and "0 open" in out, out
    assert run(HISTORY, target="6.000")[0] == 2
