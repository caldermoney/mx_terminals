#!/usr/bin/env python3
"""Turn shipments/<name>/input.md into charges.md and check.md. Standard library only.
Run from the workspace root:  python _tools/calculate.py shipments/<name>
Rates come from the CSV files. The rules it follows are in terminal-costs/ and line-costs/."""
import math, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sql"))
sys.dont_write_bytecode = True
from build_db import build, queries

KINDS = {"DC": "DRY", "GP": "DRY", "DV": "DRY", "ST": "DRY", "SD": "DRY", "HC": "DRY", "HQ": "DRY",
         "RF": "REEFER", "RH": "REEFER", "HR": "REEFER", "NOR": "REEFER_USED_AS_DRY",
         "OT": "OPEN_TOP", "FR": "FLAT_RACK", "TK": "ISOTANK"}
MOVES = {"VESSEL_TO_YARD", "YARD_TO_TRUCK", "TRUCK_TO_YARD", "TERMINAL_HAULAGE", "RELEASE_PACKAGE", "YARD_STACKING"}
# "Add one terminal move" and "see the reload line" notes in extras.csv
COMPANIONS = {("OCUPA", "DESYCON"): "Terminal move for inspection", ("OCUPA", "Previo ocular (visual)"): "Terminal move for inspection",
              ("APM", "DESYCON"): "Move to inspection area and back", ("APM", "Previo ocular (visual)"): "Move to inspection area and back",
              ("ATP", "DESYCON: unload line"): "DESYCON: reload line", ("ATP", "DESYCON: reload line"): "DESYCON: unload line"}
FREE_STORAGE = 7
SAME_LINE = {"sealand": "Maersk", "hamburgsud": "Maersk", "hamburgsd": "Maersk"}  # brands of one line
SECTIONS = ["Terminal handling", "Empty return", "Terminal storage", "Inspection and extras", "Line local charges", "Line demurrage"]


class InputError(Exception):
    pass


def read_input(path):
    out = {}
    for text in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*-\s*([a-z_0-9]+):(.*)$", text)
        if m:
            out[m[1]] = re.split(r"(?:^|\s)#", m[2], maxsplit=1)[0].strip()
    return out


def period(text):
    """First and last day of a date written as 2026, 2026-07 or 2026-07-24; None if it has no date."""
    m = re.match(r"(\d{4})(?:-(\d\d))?(?:-(\d\d))?", str(text or ""))
    if not m:
        return None
    return date(int(m[1]), int(m[2] or 1), int(m[3] or 1)), date(int(m[1]), int(m[2] or 12), int(m[3] or 28))


def july(day):
    """The 1 July on or before a day: terminals usually raise prices around then."""
    return date(day.year if day.month >= 7 else day.year - 1, 7, 1)


class Calc:
    def __init__(self, inp, today=None):
        self.i, self.today = inp, today or date.today()
        self.db, self.sql = build(":memory:"), queries()
        self.lines, self.missing, self.confirm, self.notes, self.possible, self.days, self.errors = [], [], [], [], [], [], []
        self.refs, self.base, self.unpriced_marks = [], {1: 0, 2: 0}, []
        self.early, self.dates, self.out = {}, [], None

    # --- input helpers
    def get(self, key):
        return (self.i.get(key) or "").strip()

    def yes(self, key):
        v = self.get(key).lower()
        if v not in ("", "no", "yes"):
            raise InputError(f"{key} must be yes or no, not '{v}'")
        return v == "yes"

    def day(self, key):
        v = self.get(key)
        try:
            return date.fromisoformat(v) if v else None
        except ValueError:
            raise InputError(f"{key} is not a YYYY-MM-DD date: '{v}'")

    def num(self, key, default=None, whole=False):
        v = self.get(key)
        if not v:
            return default
        try:
            n = int(v) if whole else float(v)
        except ValueError:
            raise InputError(f"{key} is not a {'whole ' if whole else ''}number: '{v}' (no commas or units)")
        if n < 0 or not math.isfinite(n):
            raise InputError(f"{key} cannot be negative or infinite")
        return n

    def rows(self, query, *args):
        cur = self.db.execute(query, args)
        names = [c[0] for c in cur.description]
        return [dict(zip(names, r)) for r in cur.fetchall()]

    # --- output helpers
    def add(self, section, item, qty, unit, rate, currency, iva, status, when, since=None, used=None):
        """since: when the rate started, if the file says so. used: the day the charge happens, gate-out if not given."""
        when, used = str(when or ""), used or self.out
        span = period(when)
        if currency == "MXN" and status in ("BILLED", "TARIFF") and span and (max(self.today, used) - span[1]).days > 365:
            status = "CHECK"  # a rate dated only by year or month counts from the end of that period
        start = period(since)[0] if period(since) else july(span[0]) if span and currency == "MXN" and section != SECTIONS[1] else None
        if start and used < start:
            self.early[item.split(": ")[0]] = start
        if status not in ("BILLED", "TARIFF", "PUBLISHED"):
            self.confirm.append(f"{item}: status {status}, rate dated {when or 'unknown'}")
        if iva == "ASK":
            self.confirm.append(f"{item}: IVA not known, shown without it")
        self.lines.append(dict(section=section, item=item, qty=qty, unit=unit, rate=rate, amount=round(qty * rate + 1e-9, 2),
                               currency=currency, iva=iva, status=status, when=when))

    def no_rate(self, message, row=None, rate=None, qty=None, unit="", currency="MXN", where=""):
        """A missing rate: say so, and show the most expensive rate of the category beside it. Never in the totals."""
        self.missing.append(message)
        if row is None:
            self.refs.append(dict(message=message, rate=None))
            return
        self.refs.append(dict(message=message, rate=row[rate], unit=unit, currency=currency, where=where or row.get("terminal") or row.get("line"),
                              qty=qty, amount=round(qty * row[rate] + 1e-9, 2) if qty else None))

    def highest(self, rate, query, *args):
        rows = [r for r in self.rows(query, *args) if r[rate] is not None]
        return max(rows, key=lambda r: r[rate], default=None)

    def cross(self, block, args, mine):
        got = self.db.execute(self.sql[block], args).fetchone()[0] or 0
        if abs(got - mine) > 0.011:
            self.errors.append(f"{block}: calculator {mine:.2f}, SQL {got:.2f}")

    def tiers(self, rows, first, last, lo, hi):
        """[(row, days)] priced day by day from first to last, plus the days with no rate."""
        found, blank = [], 0
        for n in range(first, last + 1):
            row = next((r for r in rows if r[lo] <= n and (r[hi] is None or n <= r[hi])), None)
            if row is None:
                blank += 1
            elif found and found[-1][0] is row:
                found[-1][1] += 1
            else:
                found.append([row, 1])
        return found, blank

    # --- the run
    def run(self):
        load = self.get("load").upper()
        if load not in ("FCL", "LCL"):
            raise InputError("load must be FCL or LCL")
        self.terminal = self.get("terminal").upper()
        known = [r["terminal"] for r in self.rows("SELECT DISTINCT terminal FROM standard_charges")]
        if self.terminal not in known:
            raise InputError(f"terminal must be one of {', '.join(known)}")
        arrival, self.out = self.day("arrival_date"), self.day("gate_out_date")
        self.floor = self.day("floor_date")
        if not (arrival or self.floor or (load == "LCL" and self.day("deconsolidation_date"))):
            raise InputError("arrival_date is empty")
        if not self.out:
            raise InputError("gate_out_date is empty")
        self.arrival = arrival or self.floor
        if self.floor is None:
            self.floor = self.arrival
            if load == "FCL":
                self.notes.append("floor_date not given: arrival_date used as the day the container touched the ground. They can be days apart.")
        if self.floor and self.arrival and self.floor < self.arrival:
            raise InputError("floor_date is before arrival_date")
        kg = self.num("weight_kg")
        self.tonnes = kg / 1000 if kg else None
        self.fcl() if load == "FCL" else self.lcl()
        self.check_dates()
        return self

    def check_dates(self):
        """Rates belong to a period. Outside it the amounts are still shown, but the verdict is a fail."""
        if self.early:
            names = list(self.early)
            self.dates.append(f"Dates: {len(names)} rate{'s' * (len(names) > 1)} used here start on file after this shipment, the latest on {max(self.early.values())}: "
                              f"{', '.join(names[:4])}{'...' if len(names) > 4 else ''}. Price it with the rates of its own date")
        seen = [period(v)[1] for table in ("standard_charges", "lcl_charges") for r in self.rows(f"SELECT * FROM {table} WHERE terminal = ?", self.terminal)
                for v in (r.get("since"), r["last_billed"]) if period(v)]
        if seen:
            rise = july(max(seen)).replace(year=july(max(seen)).year + 1)
            if self.out >= rise:
                self.dates.append(f"Dates: gate-out {self.out} is after the increase {self.terminal} usually makes around {rise}. These are the rates before it; expect 10% to 16% more")

    def storage_days(self, day1):
        if self.out < day1:
            raise InputError("gate_out_date is before day 1 of storage")
        paid = max(0, (self.out - day1).days + 1 - FREE_STORAGE)
        if self.terminal == "OCUPA" and self.get("load").upper() == "FCL":
            a, b = self.get("floor_time"), self.get("gate_out_time")
            for v in (a, b):
                if v and not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", v):
                    raise InputError(f"time must be HH:MM, not '{v}'")
            if a and b:
                if b > a and (self.out - day1).days + 2 > FREE_STORAGE:
                    paid += 1
                    self.notes.append("OCUPA: left after the hour it entered, so one storage day was added.")
            else:
                self.notes.append("OCUPA cuts days at the hour the container entered. If it leaves after that hour, storage is one day more than shown.")
        self.days.append(("Terminal storage", day1, FREE_STORAGE, day1 + timedelta(FREE_STORAGE - 1), self.out, paid))
        return paid

    def surcharges(self, kind):
        """[(name, pct on moves, pct on storage, status)]"""
        table = {r["condition"]: r for r in self.rows("SELECT * FROM equipment_surcharges WHERE terminal = ?", self.terminal)}
        height, sides = self.yes("over_height"), self.num("over_width_sides", 0, whole=True)
        if sides > 2:
            raise InputError("over_width_sides must be 0, 1 or 2")
        over, special = int(height) + sides, kind in ("OPEN_TOP", "FLAT_RACK", "ISOTANK")
        found = []

        def use(name, moves, storage):
            r = table[name]
            found.append((name.replace("_", " ").lower(), moves, storage, "BILLED" if r["seen_on_invoice"] == "yes" else "TARIFF"))

        def none(what, condition, times=1):
            self.unpriced_marks.append((what, condition, times))  # priced for reference once the base is known

        if self.yes("dangerous"):
            if self.terminal == "IPM":
                self.extra_row("Dangerous goods charge", None)
            elif "DANGEROUS_GOODS" in table:
                pct = table["DANGEROUS_GOODS"]["surcharge_pct"]
                imo = self.get("imo_class")
                if self.terminal == "CONTECON" and re.match(r"[17](\.|$)", imo):
                    pct = 200
                elif self.terminal == "CONTECON" and not imo:
                    self.notes.append("CONTECON doubles the dangerous goods surcharge for IMO classes 1 and 7. imo_class was not given.")
                use("DANGEROUS_GOODS", pct, pct)
            else:
                none("dangerous goods", "DANGEROUS_GOODS")
        if over:
            if self.terminal in ("SSA", "OCUPA"):
                use("OVERSIZED", 100, 100 * over)
            elif self.terminal == "CONTECON":
                use("OVERSIZED", 100 * over, 100 * over)
            elif self.terminal in ("TIMSA", "APM", "LCT"):
                use("OVERSIZED", 100, 100)
            elif self.terminal == "ICAVE":
                use("SPECIAL_CARGO", 100, 100)
            else:
                none("oversized cargo", "OVERSIZED", over)
        elif kind == "OPEN_TOP" and self.terminal == "SSA":
            use("OVERSIZED", 100, 0)
            self.notes.append("SSA billed open top moves at twice the rate, so the moves carry the surcharge. Storage does not, as no oversize was given.")
        if special:
            if self.terminal == "LCT":
                use("OPEN_TOP_FLAT_RACK_ISOTANK", 100, 100)
            elif not over and self.terminal != "SSA":
                self.notes.append(f"{self.terminal}: no surcharge applied for {kind}, as no oversize was given. Confirm with the terminal.")
            elif not over and kind != "OPEN_TOP":
                self.notes.append(f"SSA: no surcharge applied for {kind}, as no oversize was given. Confirm with the terminal.")
        if kind == "REEFER":
            if self.terminal in ("SSA", "OCUPA"):
                use("REEFER", 100, 100)
            else:
                none("refrigerated containers", "REEFER")
            if "connection" not in self.get("extras").lower() and "power" not in self.get("extras").lower():
                own = self.rows("SELECT * FROM extras WHERE terminal = ? AND (charge LIKE 'Reefer connection%' OR charge LIKE 'Reefer power%')", self.terminal)
                own = [r for r in own if " ft" not in r["charge"] or f"{self.size} ft" in r["charge"]]
                if own:
                    self.missing.append("Reefer connection: add it in extras with the number of days, or confirm it does not apply")
                else:
                    r = self.highest("rate_mxn", "SELECT * FROM extras WHERE charge LIKE 'Reefer connection%'")
                    self.no_rate(f"{self.terminal} reefer connection: no rate for {self.size} ft", r, "rate_mxn", None, "container-day")
        return found

    def fcl(self):
        m = re.fullmatch(r"(20|40|45)\s*'?\s*([A-Z]*)", self.get("container_type").upper())
        if not m or (m[2] and m[2] not in KINDS):
            raise InputError(f"container_type not recognised: '{self.get('container_type')}'. Examples: 20DC, 40HC, 40RF, 20OT")
        self.size, kind = int(m[1]), KINDS.get(m[2] or "DC")
        n = self.num("containers", 1, whole=True)
        bls = self.num("bls", 1, whole=True)
        if n < 1 or bls < 1:
            raise InputError("containers and bls must be at least 1")
        self.n = n
        lines = [r["line"] for r in self.rows("SELECT line FROM line_rules")]
        plain = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("(esl)", ""))
        asked = SAME_LINE.get(plain(self.get("line")), self.get("line"))
        line = next((x for x in lines if asked and plain(x) == plain(asked)), None)
        if not line:
            raise InputError(f"line must be one of: {', '.join(lines)}")

        if self.get("move").upper() not in ("", "CY_PORT", "CY_RAIL", "DOOR_TRUCK", "DOOR_RAIL"):
            raise InputError(f"move not recognised: '{self.get('move')}'")

        # terminal handling
        std = self.rows("SELECT * FROM standard_charges WHERE terminal = ?", self.terminal)
        port = std[0]["port"]
        extra_names = self.parse_extras()
        fits = lambda r: r["size_ft"] in ("ANY", str(self.size))
        for charge in dict.fromkeys(r["charge"] for r in std if r["applies"] == "ALWAYS"):
            if not any(fits(r) for r in std if r["charge"] == charge):
                r = self.highest("rate_mxn", "SELECT * FROM standard_charges WHERE charge = ? AND basis = 'CONTAINER'", charge)
                self.no_rate(f"{self.terminal} {charge}: no rate for {self.size} ft", r, "rate_mxn", n, "container")
        always = [r for r in std if r["applies"] == "ALWAYS" and fits(r)]
        self.cross("release", dict(terminal=self.terminal, size=self.size, containers=n),
                   round(sum(r["rate_mxn"] for r in always if r["basis"] == "CONTAINER") * n, 2))
        package = next((x for x, _ in extra_names if "package" in x.lower()), None)
        if package:
            gone = [r["charge"] for r in always if r["charge"] in MOVES]
            always = [r for r in always if r["charge"] not in MOVES]
            self.notes.append(f"'{package}' replaces these standard charges: {', '.join(gone)}.")
        marks = self.surcharges(kind)
        for r in always:
            when = r["last_billed"] or r["since"]
            if r["basis"] == "TON":
                if self.tonnes is None:
                    self.missing.append(f"{self.terminal} {r['charge']}: charged per tonne, weight_kg is empty")
                else:
                    self.add(SECTIONS[0], r["name_on_invoice"], math.ceil(self.tonnes - 1e-9), "tonne", r["rate_mxn"], "MXN", 16, r["status"], when, r["since"])
                continue
            self.add(SECTIONS[0], r["name_on_invoice"], n, "container", r["rate_mxn"], "MXN", 16, r["status"], when, r["since"])
            if r["charge"] in MOVES:
                self.mark(SECTIONS[0], r["name_on_invoice"], n, "container", r["rate_mxn"], marks, 1, when)
        if self.floor.weekday() == 6:
            if self.terminal == "OCUPA" and not package and "Sunday surcharge on vessel-to-yard" not in [x for x, _ in extra_names]:
                self.extra_row("Sunday surcharge on vessel-to-yard", None, SECTIONS[0])
            elif self.terminal != "OCUPA":
                self.notes.append(f"The container touched the ground on a Sunday. {self.terminal} may add a surcharge to that move; none was included.")
        self.notes.append("Public holidays are not detected. A holiday move can carry a surcharge.")

        self.empty_return(line, port)

        # storage
        paid = self.storage_days(self.floor)
        if paid:
            table = self.rows("SELECT * FROM storage_rates WHERE terminal = ? AND size_ft = ? ORDER BY paid_day_from", self.terminal, self.size)
            found, blank = self.tiers(table, 1, paid, "paid_day_from", "paid_day_to")
            for r, d in found:
                name = f"Storage, paid days {r['paid_day_from']}-{r['paid_day_to'] or 'on'}"
                self.add(SECTIONS[2], name, d * n, "container-day", r["rate_mxn_per_day"], "MXN", 16, r["status"], r["since"], r["since"])
                self.mark(SECTIONS[2], name, d * n, "container-day", r["rate_mxn_per_day"], marks, 2, r["since"])
            self.cross("storage", dict(terminal=self.terminal, size=self.size, days=paid, containers=n),
                       round(sum(r["rate_mxn_per_day"] * d for r, d in found) * n, 2))
            self.long_stay(table, paid)
            if marks and any(l["item"].startswith("Long stay") for l in self.lines):
                self.notes.append("The long stay surcharge was taken on the plain storage rate. With special cargo the terminal may take it on the higher one. Confirm.")
            if blank:
                r = self.highest("rate_mxn_per_day", "SELECT * FROM storage_rates WHERE size_ft = ?", self.size)
                self.no_rate(f"Storage: {blank} of {paid} paid days have no rate at {self.terminal} for {self.size} ft", r, "rate_mxn_per_day", blank * n, "container-day")
            fees = [r for r in std if r["applies"] == "IF_STORAGE" and fits(r)]
            for r in fees:
                when = r["last_billed"] or r["since"]
                self.add(SECTIONS[0], r["name_on_invoice"], n, "container", r["rate_mxn"], "MXN", 16, r["status"], when, r["since"])
                if r["charge"] in MOVES:
                    self.mark(SECTIONS[0], r["name_on_invoice"], n, "container", r["rate_mxn"], marks, 1, when)
            self.cross("admin_fee", dict(terminal=self.terminal, containers=n), round(sum(r["rate_mxn"] for r in fees) * n, 2))
            if not fees:
                self.notes.append(f"No administration fee on file for {self.terminal}.")

        for name, units in extra_names:
            self.extra_row(name, units)
            other = COMPANIONS.get((self.terminal, name))
            if other and other not in [x for x, _ in extra_names]:
                self.extra_row(other, None)
        if extra_names and marks:
            self.notes.append("Special cargo surcharges were not applied to inspection and extra charges. Confirm with the terminal.")
        for what, condition, times in self.unpriced_marks:
            r = self.highest("surcharge_pct", "SELECT * FROM equipment_surcharges WHERE condition = ?", condition)
            pct = r["surcharge_pct"] * times
            self.no_rate(f"{self.terminal}: surcharge for {what} is not on file", dict(r, amount=(self.base[1] + self.base[2]) * pct / 100),
                         "amount", 1, f"+{pct}% on moves and storage")
        self.line_charges(line, kind, n, bls, port)

    def long_stay(self, table, paid):
        """A surcharge on each storage day from a given day of the stay, counted with the free days."""
        rule = next(iter(self.rows("SELECT * FROM equipment_surcharges WHERE terminal = ? AND condition = 'LONG_STAY'", self.terminal)), None)
        if rule and paid + FREE_STORAGE >= rule["from_stay_day"]:
            for r, d in self.tiers(table, rule["from_stay_day"] - FREE_STORAGE, paid, "paid_day_from", "paid_day_to")[0]:
                self.add(SECTIONS[2], f"Long stay, day {rule['from_stay_day']} on: +{rule['surcharge_pct']}%", d * self.n, "container-day",
                         round(r["rate_mxn_per_day"] * rule["surcharge_pct"] / 100, 4), "MXN", 16, "TARIFF", r["since"])

    def empty_return(self, line, port):
        """When it applies: the table under Empty return in terminal-costs/rules.md. First case that fits wins."""
        yard, move, n = self.get("empty_yard"), self.get("move").upper(), self.n
        if self.yes("shipper_owned"):
            self.notes.append("Shipper-owned container: it does not go back to the line, so no empty return charge.")
            return
        if self.yes("client_returns_empty"):
            self.notes.append("The client returns the empty: no empty return charge. A late return creates demurrage at the client's cost.")
            return
        if yard.upper() == "NONE":
            self.notes.append("empty_yard is NONE: the container does not go back to a yard, so no empty return charge. Get the line's written approval.")
            return
        wash = "Cleaning, 40 ft reefer" if self.get("container_type").upper().endswith(("RF", "RH", "HR")) else "Simple cleaning, dry"
        if port == "Manzanillo":
            r = self.rows("SELECT * FROM extras WHERE terminal = 'SSA' AND charge = ?", wash)[0]
            self.possible.append(f"Washing the empty, if the yard asks for it: MXN {r['rate_mxn']:,.2f} per container at SSA. Other yards charge up to 1,550")
        if yard:
            r = next((r for r in self.rows("SELECT * FROM empty_return_by_yard WHERE port = ?", port) if r["yard"].lower() == yard.lower()), None)
            if r:
                self.add(SECTIONS[1], f"Empty return, {r['yard']}", n, "container", r["rate_mxn"], "MXN", 16, r["status"], r["since"], r["since"])
            else:
                self.no_empty(f"Empty return at '{yard}', {port}: yard not on file")
            return
        if move.startswith("DOOR"):
            self.notes.append("Empty return: not included, because the line delivers to the door and its own truck takes the empty back. "
                              "If the line's instruction leaves the return to us, write the yard in empty_yard")
            return
        if move == "CY_RAIL":
            self.no_empty("Empty return after rail: the empty goes back to an inland yard, and no inland price is on file. Ask the line which, then write the yard in empty_yard")
            return
        by = {r["line"]: r for r in self.rows("SELECT * FROM empty_return_by_line WHERE port = ?", port)}
        r = by.get(line) or by.get("LINE_NOT_KNOWN")
        if not r:
            self.no_empty(f"Empty return at {port}: no rate on file. Ask for the yard and its price")
            return
        self.add(SECTIONS[1], f"Empty return, usual yard {r['usual_yard']}", n, "container", r["quote_high_mxn"], "MXN", 16,
                 "BILLED" if r["certainty"] == "HIGH" else f"{r['certainty']} certainty", "")
        if r["quote_low_mxn"] != r["quote_high_mxn"]:
            self.notes.append(f"Empty return ranges from {r['quote_low_mxn']:,} to {r['quote_high_mxn']:,} MXN; the higher figure is used.")

    def no_empty(self, message):
        r = self.highest("rate_mxn", "SELECT * FROM empty_return_by_yard")
        self.no_rate(message, r, "rate_mxn", self.n, "container", where=f"{r['yard']}, {r['port']}")

    def mark(self, section, item, qty, unit, rate, marks, where, when):
        self.base[where] += qty * rate
        for m in marks:
            if m[where]:
                self.add(section, f"{item}: {m[0]} +{m[where]}%", qty, unit, round(rate * m[where] / 100, 4), "MXN", 16, m[3], when)

    def parse_extras(self):
        out = []
        for part in filter(None, (p.strip() for p in self.get("extras").split(" + "))):
            m = re.fullmatch(r"(.*?)(?:\s*\*\s*(\d+(?:\.\d+)?))?", part)
            out.append((m[1], float(m[2]) if m[2] else None))
        return out

    def extra_row(self, name, units, section=SECTIONS[3]):
        steps = [r for r in self.rows("SELECT * FROM extras WHERE terminal IN (?, 'DEPOT')", self.terminal) if r["charge"].lower() == name.lower()]
        r = steps[0] if steps else None
        if r and r["day_from"] and units:
            if units != int(units):
                raise InputError(f"{name}: the number of days must be whole")
            for s, d in self.tiers(steps, 1, int(units), "day_from", "day_to")[0]:
                self.add(section, f"{s['charge']}, days {s['day_from']}-{s['day_to'] or 'on'}", d * self.n, "container-day", s["rate_mxn"], "MXN", 16, s["status"], s["last_billed"])
            return
        if not r:
            self.no_extra(f"Extra '{name}': not in extras.csv for {self.terminal}. Use the exact name, or search tariffs/", name, units)
            return
        if r["basis"] == "CONTAINER":
            qty, unit = self.n * (units or 1), "container"
        elif r["basis"] == "CONTAINER_DAY":
            qty, unit = (units or 0) * self.n, "container-day"
        elif r["basis"] == "TON":
            qty, unit = units or self.tonnes, "tonne"
            qty = max(qty, (r["min_units"] or 0) * self.n) if qty else 0
        else:
            qty, unit = units or 1, r["basis"].lower().replace("_", "-")
        if not qty:
            self.missing.append(f"{name}: " + ("weight_kg is empty" if r["basis"] == "TON" else "write the number of days, e.g. * 3"))
            return
        self.add(section, r["charge"], qty, unit, r["rate_mxn"], "MXN", 16, r["status"], r["last_billed"])

    def no_extra(self, message, name, units):
        """The category is the kind of service the name mentions."""
        words = next((w for w in (("desycon",), ("previo", "visual", "ocular"), ("fumigation",), ("clean", "wash"), ("labour",), ("connection", "power"),
                                  ("validation", "data"), ("clerk",), ("contractor",), ("express",), ("appointment",)) if any(x in name.lower() for x in w)), ())
        rows = [r for r in self.rows("SELECT * FROM extras") if any(x in r["charge"].lower() for x in words) and "package" not in r["charge"].lower()]
        rows = [r for r in rows if r["basis"] == "CONTAINER"] or rows
        r = max(rows, key=lambda r: r["rate_mxn"], default=None)
        if r and r["basis"] == "CONTAINER":
            qty = self.n * (units or 1)
        else:
            qty = units  # days, hours and people are not known unless given
        self.no_rate(message, r, "rate_mxn", qty, r["basis"].lower().replace("_", "-") if r else "", where=f"{r['terminal']}, {r['charge']}" if r else "")

    def line_charges(self, line, kind, n, bls, port):
        rule = self.rows("SELECT * FROM line_rules WHERE line = ?", line)[0]
        local = self.rows("SELECT * FROM local_charges WHERE line = ?", line)
        fits = lambda r: r["equipment"] == "ANY" or (r["equipment"] == "NOT_REEFER" and kind != "REEFER") or kind in r["equipment"].split("|")
        qty = lambda r: n if r["basis"] == "CONTAINER" else bls
        fixed = [r for r in local if r["applies"] == "ALWAYS"]
        group = lambda r: r["charge"].split(",")[0]
        for g in dict.fromkeys(group(r) for r in fixed):
            if not any(fits(r) for r in fixed if group(r) == g):
                r = max((r for r in fixed if group(r) == g), key=lambda r: r["usd"])
                self.no_rate(f"{line} {g}: no rate for {kind}", r, "usd", qty(r), r["basis"].lower(), "USD", f"{line}, {r['equipment']}")
        for r in local:
            if not fits(r):
                continue
            if r["applies"] == "ALWAYS" or r["applies"] == "IF_PORT_" + port.upper().replace(" ", "_"):
                self.add(SECTIONS[4], r["charge"], qty(r), r["basis"].lower(), r["usd"], "USD", r["iva_pct"], r["confidence"], r["last_billed"] or r["since"])
            elif r["applies"] == "SOMETIMES":
                self.possible.append(f"{line} {r['charge']}: USD {r['usd']} per {r['basis'].lower()}")
        self.cross("local_charges", dict(line=line, equipment=kind, containers=n),
                   round(sum(r["usd"] * (n if r["basis"] == "CONTAINER" else 1) for r in fixed if fits(r)), 2))
        if not fixed:
            self.no_local(line, fits, qty)
        self.possible.append(f"{line} container guarantee, a refundable deposit: {rule['container_guarantee']}")

        if self.yes("shipper_owned"):
            self.notes.append("Shipper-owned container: no demurrage.")
            return
        back = self.day("empty_return_date")
        if not back and self.day("delivery_date"):
            back = self.day("delivery_date") + timedelta(1)
            self.notes.append("empty_return_date not given: delivery_date + 1 day used.")
        if not back:
            self.missing.append("Demurrage: empty_return_date is empty")
            return
        if back < self.out:
            raise InputError("the empty return is before gate_out_date")
        start = rule["day_1_is"]
        day1 = (self.arrival if "arrival" in start else self.floor) + timedelta(1 if "day after" in start else 0)
        if start == "ASK":
            self.notes.append(f"{line}: the rule for day 1 of demurrage is not known; discharge date assumed.")
        move = self.get("move").upper() or "CY_PORT"
        table = self.rows("SELECT * FROM demurrage_tariffs WHERE line = ? ORDER BY day_from", line)

        def pick(eq):
            return [r for r in table if eq in r["equipment"].split("|") and str(self.size) in str(r["sizes_ft"]).split("|")
                    and (r["move"] in (move, "ALL") or move.startswith(r["move"] + "_"))]
        eq = kind
        if self.yes("dangerous"):
            if pick("DANGEROUS"):
                eq = "DANGEROUS"
            else:
                self.notes.append(f"{line}: no separate demurrage scale for dangerous goods on file; the {kind} scale is used.")
        scale = pick(eq)
        free = self.num("free_days", whole=True)
        if free is None:
            free = next((r["day_to"] for r in scale if r["day_from"] == 1 and r["usd_per_day"] == 0), None)
            if free is None:
                self.missing.append(f"Demurrage: free_days is empty and {line} has no published standard. Read it in the booking")
                return
            self.notes.append(f"free_days not given: {line}'s published standard of {free} days used. The booking may give more.")
        late = max(0, (back - day1).days + 1 - free)
        self.days.append(("Line demurrage", day1, free, day1 + timedelta(free - 1), back, late))
        if not late:
            return
        dearest = self.top_demurrage(eq)
        label = f"{dearest['line']}, {dearest['equipment'].replace('|', '/')} {str(dearest['sizes_ft']).replace('|', '/')} ft"
        if rule["demurrage_quote"] == "ASK_LINE":
            self.no_rate(f"Demurrage: {late} late days, but {line} has no daily rate on file. Ask the line", dearest, "usd_per_day", late * n, "container-day", "USD", label)
            return
        found, blank = self.tiers(scale, free + 1, free + late, "day_from", "day_to")
        iva = rule["demurrage_iva_pct"]
        for r, d in found:
            name = f"Demurrage, day {r['day_from']}-{r['day_to'] or 'on'} rate"
            self.add(SECTIONS[5], name, d * n, "container-day", r["usd_per_day"], "USD", iva, r["confidence"], r["since"],
                     r["since"] if r["confidence"] in ("PUBLISHED", "LINE_NOTICE") else None, back)  # for the others, since is only when it was first seen
        self.cross("demurrage", dict(line=line, equipment=eq, size=self.size, move=move, free_days=free, days=late, containers=n),
                   round(sum(r["usd_per_day"] * d for r, d in found) * n, 2))
        if blank:
            self.no_rate(f"Demurrage: {blank} of {late} late days have no rate on file for {line}, {eq} {self.size} ft",
                         dearest, "usd_per_day", blank * n, "container-day", "USD", label)
        if rule["demurrage_quote"] == "CONFIRM":
            self.confirm.append(f"Demurrage: {line} does not publish its tariff. Estimate only; get the line's figure")

    def no_local(self, line, fits, qty):
        """A line with no local charge on file: the reference is the dearest set of fixed charges of any line."""
        sums = {}
        for r in self.rows("SELECT * FROM local_charges WHERE applies = 'ALWAYS'"):
            if fits(r):
                sums[r["line"]] = sums.get(r["line"], 0) + r["usd"] * qty(r)
        top = max(sums, key=sums.get)
        self.no_rate(f"{line} local charges: none on file. Ask the line", dict(line=top, usd=round(sums[top], 2)), "usd", 1, "shipment", "USD")

    def top_demurrage(self, eq):
        """Dearest day of any line for this equipment and size; then this equipment in any size; then any equipment."""
        rows = self.rows("SELECT * FROM demurrage_tariffs")
        same = [r for r in rows if eq in r["equipment"].split("|")]
        sized = [r for r in same if str(self.size) in str(r["sizes_ft"]).split("|")]
        return max(sized or same or rows, key=lambda r: r["usd_per_day"])

    def lcl_reference(self, units, paid, special):
        """This terminal has no LCL rates: every charge is missing, each with its dearest equivalent."""
        def one(what, like, unit, days=1, doubled=False):
            r = self.highest("rate_mxn", "SELECT * FROM lcl_charges WHERE charge LIKE ?", like)
            qty = days if r["basis"] == "EVENT" else max(units, r["min_units"] or 0) * days
            r = dict(r, rate_mxn=r["rate_mxn"] * (2 if doubled else 1))
            self.no_rate(f"{self.terminal} LCL {what}{', dangerous or oversized' if doubled else ''}: no rate on file. Search tariffs/{self.terminal}.csv", r, "rate_mxn", qty, unit)
        one("documentation", "Documentation", "event")
        one("delivery", "Delivery%", "t or m3", doubled=special)
        if paid:
            one("administration", "Administration%", "t or m3")
            one(f"storage, {paid} days", "Storage, paid%", "t or m3 x day", paid, special)

    def lcl(self):
        volume, longest = self.num("volume_m3"), 0
        if self.get("pieces"):
            volume = 0
            for part in self.get("pieces").split("+"):
                m = re.fullmatch(r"\s*(\d+)\s*x\s*([\d.]+)\s*x\s*([\d.]+)\s*x\s*([\d.]+)\s*(?:cm)?\s*", part, re.I)
                if not m:
                    raise InputError(f"pieces not understood: '{part.strip()}'. Write: 2 x 120x100x150 (cm)")
                longest = max(longest, *(float(x) for x in m.groups()[1:]))
                volume += int(m[1]) * float(m[2]) * float(m[3]) * float(m[4]) / 1e6
        if not volume or not self.tonnes:
            raise InputError("LCL needs weight_kg, and pieces or volume_m3")
        units = math.ceil(max(volume, self.tonnes) - 1e-9)
        table = self.rows("SELECT * FROM lcl_charges WHERE terminal = ?", self.terminal)
        size = lambda r: max(units, r["min_units"] or 0)
        self.billable = f"{volume:.3f} m3 and {self.tonnes:.3f} t: billed as {max(units, 9)} (the greater, rounded up, minimum 9)"
        day1 = self.day("deconsolidation_date")
        if not day1:
            day1 = self.floor
            self.confirm.append("Storage days: deconsolidation_date is empty, so the arrival or floor date was used. Real storage is probably lower")
        paid = self.storage_days(day1)
        danger = self.yes("dangerous")
        over = int(self.yes("over_height")) + self.num("over_width_sides", 0, whole=True)
        if not table:
            self.lcl_reference(units, paid, danger or over > 0)
        for r in table:
            if r["applies"] == "ALWAYS" or (r["applies"] == "IF_STORAGE" and paid and r["basis"] != "TON_M3_DAY"):
                q, u = (size(r), "t or m3") if r["basis"] == "TON_M3" else (1, "event")
                self.add(SECTIONS[0], r["charge"], q, u, r["rate_mxn"], "MXN", 16, r["status"], r["last_billed"])
        if self.tonnes > 35 and self.terminal == "OCUPA":
            self.missing.append("OCUPA: the delivery rate covers up to 35 t")
        if units > 35 and self.terminal == "SSA":
            self.missing.append("SSA: over 35 t or m3 the terminal quotes the delivery case by case")
        if longest > 140 and self.terminal == "SSA":
            self.confirm.append("SSA: a piece with a side over 1.4 m, or over 3.5 t, can need a special delivery that SSA quotes case by case")
        steps = []
        for r in table:
            m = re.fullmatch(r"Storage, paid days? (\d+)(?:-(\d+)| on)", r["charge"])
            if m:
                steps.append(dict(r, lo=int(m[1]), hi=int(m[2]) if m[2] else None))
        found, blank = self.tiers(steps, 1, paid, "lo", "hi")
        for r, d in found:
            self.add(SECTIONS[2], r["charge"], size(r) * d, "t or m3 x day", r["rate_mxn"], "MXN", 16, r["status"], r["last_billed"])
        if blank and table:
            r = self.highest("rate_mxn", "SELECT * FROM lcl_charges WHERE charge LIKE 'Storage, paid%'")
            self.no_rate(f"Storage: {blank} of {paid} paid days have no rate at {self.terminal}", r, "rate_mxn", size(r) * blank, "t or m3 x day")
        if paid > 15 and self.terminal == "SSA":
            self.notes.append("SSA's printed rule 13 puts every storage day at the rate of the last step. In July 2026 it billed step by step, as here. If it applies the rule, storage is higher.")
        for name, k in self.parse_extras():
            r = next((r for r in table if r["charge"].lower() == name.lower() and r["applies"] in ("IF_INSPECTION", "IF_EVENT")), None)
            if r:
                by_size = r["basis"] == "TON_M3"
                self.add(SECTIONS[3], r["charge"], size(r) * (k or 1) if by_size else (k or 1), "t or m3" if by_size else r["basis"].lower().replace("_", "-"),
                         r["rate_mxn"], "MXN", 16, r["status"], r["last_billed"])
            else:
                word = name.split()[0].lower()
                r = max((r for r in self.rows("SELECT * FROM lcl_charges WHERE applies IN ('IF_INSPECTION', 'IF_EVENT')") if word in r["charge"].lower()),
                        key=lambda r: r["rate_mxn"], default=None)
                self.no_rate(f"Extra '{name}': not in lcl_charges.csv for {self.terminal}", r, "rate_mxn",
                             ((size(r) if r["basis"] == "TON_M3" else 1) * (k or 1)) if r else None,
                             ("t or m3" if r["basis"] == "TON_M3" else r["basis"].lower().replace("_", "-")) if r else "", where=f"{r['terminal']}, {r['charge']}" if r else "")
        for on, condition, times in ((danger, "LCL_DANGEROUS_GOODS", 1), (over, "LCL_OVERSIZED", over)):
            r = next(iter(self.rows("SELECT * FROM equipment_surcharges WHERE terminal = ? AND condition = ?", self.terminal, condition)), None)
            if on and r:
                for l in [l for l in self.lines if l["item"].startswith(("Delivery", "Storage", "Inspection", "Visual inspection", "Fumigation")) and "+" not in l["item"]]:
                    pct = r["surcharge_pct"] * (times if l["section"] == SECTIONS[2] else 1)
                    self.add(l["section"], f"{l['item']}: {condition[4:].replace('_', ' ').lower()} +{pct}%", l["qty"], l["unit"], round(l["rate"] * pct / 100, 4), "MXN", 16,
                             "BILLED" if r["seen_on_invoice"] == "yes" else "TARIFF", l["when"])
        self.notes.append("LCL: the consolidator holds the container, so there is no empty return or line demurrage here. "
                          "Its own charges (collect, deconsolidation) are on its invoice, not in these rates.")

    # --- results
    def total(self, currency, section=None):
        return round(sum(l["amount"] for l in self.lines if l["currency"] == currency and section in (None, l["section"])), 2)

    def iva(self, currency):
        return round(sum(l["amount"] * l["iva"] / 100 for l in self.lines if l["currency"] == currency and l["iva"] != "ASK"), 2)

    def ref_total(self, currency):
        return round(sum(r["amount"] or 0 for r in self.refs if r["rate"] is not None and r["currency"] == currency), 2)

    def ref_text(self, r):
        if r["rate"] is None:
            return "no comparable rate on file"
        if r["unit"].startswith("+"):
            return f"{r['unit']} = {r['currency']} {r['amount']:,.2f}, as at {r['where']}" if r["amount"] else f"{r['unit']}, as at {r['where']}"
        text = f"{r['currency']} {r['rate']:,.2f} per {r['unit']} ({r['where']})"
        return text + (f" x {r['qty']:g} = {r['currency']} {r['amount']:,.2f}" if r["amount"] is not None else ", quantity not known")

    def verdict(self):
        problems = self.errors + self.dates + self.missing
        return "pass" if not problems else "fail: " + "; ".join(problems)

    def report(self, name):
        money = lambda x: f"{x:,.2f}"
        out = [f"# {name}: estimated terminal and line charges", "",
               f"Generated {self.today} by `_tools/calculate.py` from [input.md](input.md). Do not edit: change the input and run it again.", ""]
        if self.missing:
            out += ["**Incomplete.** The totals leave out what is listed under Missing rates and Not priced.", ""]
        if self.dates:
            out += ["**Rates of another period.** Do not quote these totals:", ""] + [f"- {x}" for x in self.dates] + [""]
        out += ["## Totals", "", "| | MXN | USD |", "|---|---:|---:|"]
        for s in SECTIONS:
            if any(l["section"] == s for l in self.lines):
                out.append(f"| {s} | {money(self.total('MXN', s))} | {money(self.total('USD', s))} |")
        mxn, usd = self.total("MXN"), self.total("USD")
        out += [f"| **Total before IVA** | **{money(mxn)}** | **{money(usd)}** |", f"| IVA | {money(self.iva('MXN'))} | {money(self.iva('USD'))} |",
                f"| **Total with IVA** | **{money(mxn + self.iva('MXN'))}** | **{money(usd + self.iva('USD'))}** |", ""]
        if self.refs:
            rm, ru = self.ref_total("MXN"), self.ref_total("USD")
            out += ["## Missing rates, with the highest rate on file for reference", "",
                    "The reference is the most expensive rate of the same category, from another line, terminal or size. It is **not a quote** and is **not in the totals above**.", "",
                    "| Rate missing | Highest on file, for reference |", "|---|---|"]
            out += [f"| {r['message']} | {self.ref_text(r)} |" for r in self.refs]
            out += ["", f"With these references the total before IVA would be MXN {money(mxn + rm)} and USD {money(usd + ru)}.", ""]
        fx = self.num("usd_mxn")
        if fx:
            out += [f"All in MXN at {fx}: {money(mxn + usd * fx)} before IVA, {money(mxn + self.iva('MXN') + (usd + self.iva('USD')) * fx)} with IVA.", ""]
        out += ["## Days", "", "| Count | Day 1 | Free days | Last free day | Until | Days charged |", "|---|---|---:|---|---|---:|"]
        out += [f"| {a} | {b} | {c} | {d} | {e} | {f} |" for a, b, c, d, e, f in self.days] + [""]
        if hasattr(self, "billable"):
            out += [f"Billable quantity: {self.billable}.", ""]
        out += ["## Detail", ""]
        for s in SECTIONS:
            rows = [l for l in self.lines if l["section"] == s]
            if rows:
                out += [f"### {s}", "", "| Item | Quantity | Rate | Amount | Currency | IVA | Status | Rate date |", "|---|---:|---:|---:|---|---|---|---|"]
                out += [f"| {l['item']} | {l['qty']:g} {l['unit']} | {money(l['rate'])} | {money(l['amount'])} | {l['currency']} | "
                        f"{l['iva']}{'' if l['iva'] == 'ASK' else '%'} | {l['status']} | {l['when'] or '-'} |" for l in rows] + [""]
        for title, items in (("Not priced", [x for x in self.missing if x not in {r["message"] for r in self.refs}]), ("Confirm before billing", self.confirm), ("Possible extras, not in the totals", self.possible), ("Assumptions", self.notes)):
            if items:
                out += [f"## {title}", ""] + [f"- {x}" for x in dict.fromkeys(items)] + [""]
        return "\n".join(out + ["This is an estimate, settled at the real invoice.", ""])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    if not (folder / "input.md").is_file():
        sys.exit(f"No input.md in {folder}")
    charges, check = folder / "charges.md", folder / "check.md"
    try:
        c = Calc(read_input(folder / "input.md")).run()
        text, verdict = c.report(folder.resolve().name), c.verdict()
    except InputError as e:
        charges.unlink(missing_ok=True)  # an old result must not outlive a bad input
        check.write_text(f"fail: input: {e}\n", encoding="utf-8")
        sys.exit(f"fail: input: {e}")
    charges.write_text(text, encoding="utf-8")
    check.write_text(verdict + "\n", encoding="utf-8")
    print(f"MXN {c.total('MXN'):,.2f} and USD {c.total('USD'):,.2f} before IVA -> {charges}")
    for r in c.refs:
        print(f"RATE MISSING: {r['message']}\n  Highest on file, for reference only: {c.ref_text(r)}")
    print(verdict)
    sys.exit(0 if verdict == "pass" else 1)


if __name__ == "__main__":
    main()
