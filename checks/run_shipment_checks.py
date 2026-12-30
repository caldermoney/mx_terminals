#!/usr/bin/env python3
"""Run whole shipments through _tools/calculate.py and compare with the worked examples in the rules.
Run from the workspace root:  python checks/run_shipment_checks.py
If a rate changes, update the example in the rules file and the figure here together."""
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_tools"))
from calculate import Calc, InputError, SECTIONS

HANDLING, EMPTY, STORAGE, EXTRAS, LOCAL, DEMURRAGE = SECTIONS
FCL = dict(load="FCL", terminal="SSA", container_type="40HC", line="Maersk", arrival_date="2026-12-01",
           gate_out_date="2026-12-07", empty_return_date="2026-12-07")
LCL = dict(load="LCL", terminal="OCUPA", deconsolidation_date="2026-12-01", gate_out_date="2026-12-10", volume_m3="6", weight_kg="2000")
fails = 0


def test(name, base, change, expect, verdict="pass"):
    global fails
    try:
        c = Calc({**base, **change}, today=date(2026, 12, 30)).run()
        got = {k: c.total("USD" if k in (LOCAL, DEMURRAGE) else "MXN", k) for k in expect}
        ok = got == expect and c.verdict().startswith(verdict) and not c.errors
        detail = f"{got} {c.verdict()}"
    except InputError as e:
        ok, detail = expect is None, f"input error: {e}"
    fails += not ok
    print("pass" if ok else "FAIL", name, "" if ok else f"expected {expect} {verdict}, got {detail}")


# terminal-costs/rules.md
test("last free day pays nothing", FCL, {}, {STORAGE: 0, HANDLING: 10065.44, DEMURRAGE: 0})
test("SSA 40 ft, 1 to 15 December", FCL, dict(gate_out_date="2026-12-15", empty_return_date="2026-12-15"), {STORAGE: 30305.80})
test("one paid day adds the administration fee", FCL, dict(gate_out_date="2026-12-08", empty_return_date="2026-12-08"), {STORAGE: 3127.75, HANDLING: 14935.36})
test("floor date wins over arrival date", FCL, dict(floor_date="2026-12-03", gate_out_date="2026-12-09", empty_return_date="2026-12-09"), {STORAGE: 0})
# shared/charge-items.md
test("Hapag-Lloyd at SSA, 3 storage days", FCL, dict(line="hapag lloyd", gate_out_date="2026-12-10", empty_return_date="2026-12-10"),
     {HANDLING: 14935.36, EMPTY: 5000.0, STORAGE: 9383.25})
# line-costs/rules.md
test("Maersk, 21 free days, 4 late", FCL, dict(free_days="21", empty_return_date="2026-12-25"), {DEMURRAGE: 800.0, LOCAL: 235.0})
test("Hapag-Lloyd counts from the day after discharge", FCL, dict(line="Hapag-Lloyd", empty_return_date="2026-12-09"), {DEMURRAGE: 155.0})
test("CMA CGM, 2 x 20 ft open top", FCL, dict(line="CMA CGM", container_type="20OT", containers="2", free_days="14"), {LOCAL: 326.0})
test("open top moves at SSA are doubled", FCL, dict(container_type="40OT"), {HANDLING: 18676.86})
test("dangerous goods double storage", FCL, dict(dangerous="yes", gate_out_date="2026-12-08", empty_return_date="2026-12-08"), {STORAGE: 6255.50})
test("shipper-owned pays no demurrage", FCL, dict(shipper_owned="yes", empty_return_date="2026-12-29"), {DEMURRAGE: 0})
test("Altamira wharfage by weight", FCL, dict(terminal="ATP", weight_kg="20000"), {HANDLING: 5161.59})
test("OCUPA on a Sunday doubles vessel-to-yard", FCL, dict(terminal="OCUPA", arrival_date="2026-12-06", gate_out_date="2026-12-08", empty_return_date="2026-12-08"), {HANDLING: 14977.93})
test("OCUPA DESYCON brings its terminal move", FCL, dict(terminal="OCUPA", extras="DESYCON"), {EXTRAS: 11606.73})
test("LCT package replaces the release package", FCL, dict(terminal="LCT", extras="Package C-DESYCON with truck delivery"), {EXTRAS: 17523.0, HANDLING: 2140.79}, "fail: Empty return")
# terminal-costs/lcl.md
test("LCL example", LCL, {}, {HANDLING: 8104.15, STORAGE: 4855.95})
test("LCL from dimensions, 11.2 m3 bills 12", LCL, dict(volume_m3="", pieces="4 x 200x100x140", gate_out_date="2026-12-05"), {HANDLING: 8983.78, STORAGE: 0})
test("LCL heavy cargo bills by weight", LCL, dict(weight_kg="14300"), {STORAGE: 8093.25})
# what must stop
test("weight missing at Altamira", FCL, dict(terminal="ATP"), {DEMURRAGE: 0}, "fail: ATP WHARFAGE")
test("line with no demurrage rate", FCL, dict(line="Evergreen", free_days="7", empty_return_date="2026-12-20"), {DEMURRAGE: 0}, "fail: Demurrage: 13")
test("MSC days before 15 have no rate", FCL, dict(line="MSC", free_days="7", empty_return_date="2026-12-16"), {DEMURRAGE: 310.0}, "fail: Demurrage: 7 of 9")
test("no free days and no standard", FCL, dict(line="MSC"), {DEMURRAGE: 0}, "fail: Demurrage: free_days")
test("no empty return date", FCL, dict(empty_return_date=""), {DEMURRAGE: 0}, "fail: Demurrage: empty")
test("gate-out before arrival is refused", FCL, dict(gate_out_date="2026-11-30"), None)
test("LCL without weight is refused", LCL, dict(weight_kg=""), None)


def reference(name, base, change, mxn, usd):
    """The missing rates show the highest rate on file, and stay out of the totals."""
    global fails
    c = Calc({**base, **change}, today=date(2026, 12, 30)).run()
    got = (c.ref_total("MXN"), c.ref_total("USD"))
    ok = got == (mxn, usd) and c.verdict().startswith("fail") and "Highest on file" not in c.verdict() and bool(c.report("test"))
    fails += not ok
    print("pass" if ok else "FAIL", "reference:", name, "" if ok else f"expected {(mxn, usd)}, got {got} {c.refs}")


reference("Evergreen demurrage, 13 days x 200", FCL, dict(line="Evergreen", free_days="7", empty_return_date="2026-12-20"), 0, 2600.0)
reference("MSC, only the 7 days without a rate", FCL, dict(line="MSC", free_days="7", empty_return_date="2026-12-16"), 0, 1400.0)
reference("Wan Hai reefer 40 ft, 1 day x 250", FCL, dict(line="Wan Hai", container_type="40RF", free_days="7", empty_return_date="2026-12-08", extras="Reefer connection, 40 ft * 7"), 0, 250.0)
reference("empty return at Lazaro Cardenas", FCL, dict(terminal="LCT"), 5750.0, 0)
reference("45 ft wharfage at SSA", FCL, dict(container_type="45HC"), 340.23, 0)
reference("45 ft storage at TIMSA, 1 day", FCL, dict(terminal="TIMSA", container_type="45HC", gate_out_date="2026-12-08", empty_return_date="2026-12-08"), 5493.66, 0)
reference("dangerous goods at ATP, +100% on the package", FCL, dict(terminal="ATP", weight_kg="20000", dangerous="yes"), 4732.0, 0)
reference("LCL at CONTECON, no storage", LCL, dict(terminal="CONTECON", gate_out_date="2026-12-05"), 6887.71, 0)
reference("LCL at CONTECON, 3 paid days", LCL, dict(terminal="CONTECON"), 13973.95, 0)
reference("LCL at SSA past paid day 45", LCL, dict(terminal="SSA", gate_out_date="2027-01-22"), 1923.12, 0)
reference("LCL dangerous at OCUPA", LCL, dict(dangerous="yes"), 10661.4, 0)
reference("DESYCON at ICAVE", FCL, dict(terminal="ICAVE", weight_kg="20000", extras="DESYCON"), 20397.08, 0)
reference("missing input has no reference", FCL, dict(empty_return_date=""), 0, 0)
print("all pass" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
