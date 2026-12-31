# shipments: one folder per shipment, dates and cargo in, charges out

One job: turn one shipment's data into its terminal and line charges.

## Inputs

- Working (this run): `<name>/input.md`, copied from `../_templates/shipment/input.md`
- Reference (every run): `../_templates/shipment/input.md`
- Reference (when unsure how a filled form looks): `examples/fcl/input.md` and `examples/lcl/input.md`, one filled form each with its generated output

The script reads the rates itself. Do NOT load the CSV files, `../tariffs/` or other shipments. `examples/` holds the two worked examples, not shipments. Open `../terminal-costs/rules.md` or `../line-costs/rules.md` only to explain a result.

## Process

1. Copy the form: `cp -r _templates/shipment shipments/<name>`. Name it by date and route or an internal reference, never by client.
2. Fill `input.md` from what the user said. Ask, in one message, for what is missing:
   - FCL: container type, terminal, line, arrival, gate-out and empty-return dates, demurrage free days, and who returns the empty.
   - LCL: terminal, pieces with dimensions or m3, weight, deconsolidation and gate-out dates.
3. Never guess a value. Leave it blank and the script says what that changes.
4. Run `python _tools/calculate.py shipments/<name>`.
5. Give the user the totals, the days charged, and everything under Missing rates, Not priced and Confirm before billing. For each missing rate, say it is missing and give the reference: the highest rate on file of that category, never as a quote.
6. For a client quote, continue with `../shared/charge-items.md` and `../shared/quoting-policy.md`.

## Outputs

- `<name>/charges.md`: totals, day counts, each charge with its rate status, and what is missing
- `<name>/check.md`: the verdict

Both are generated. To change them, edit `input.md` and run again.

Shipment folders are committed to git, the three files together, so the history shows what was quoted and when. Decided 30 December 2026. This is why `input.md` must never carry a client name.

## Check

The script prices each day one by one, compares the totals with `../sql/queries.sql`, and writes `check.md`: `pass`, or `fail: <why>`. A `fail` means a charge has no rate or an input is missing, so the total is incomplete: do not quote it as final. A `fail: Dates` means the rates on file are not those of the shipment's dates: see "Dates" in `../shared/rate-status.md`. A `pass` can still carry rates to confirm.
