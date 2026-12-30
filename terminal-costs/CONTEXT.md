# terminal-costs: calculate what the port terminal charges

One job: from terminal, container, dates and inspection, produce handling and storage in MXN before IVA.

## Inputs

- Working (this run): the answers listed in `../CONTEXT.md`
- Reference (every run): `rules.md`
- Reference (every run): `data/standard_charges.csv`
- Reference (every run): `data/storage_rates.csv`
- Reference (every run): `data/empty_return_by_line.csv`
- Reference (every run): `data/empty_return_by_yard.csv`

Load only when needed:

- `data/extras.csv` for inspections, cleaning, appointment changes and reefer connection
- `data/equipment_surcharges.csv` for dangerous, oversized or refrigerated cargo, special equipment, Sundays and holidays
- `data/lcl_charges.csv` and `lcl.md` for loose cargo
- `data/line_terminals.csv` and `line-terminals.md` when the user names the line but not the terminal: where each line calls at each port. One `SCHEDULE` terminal: suggest it. Several: do not guess, ask for the terminal or quote each one. `LISTED` means the terminal lists the line but no current call was seen: confirm it

In long files, read only the rows of the terminal you need.

## Process

1. Loose cargo: go to `lcl.md` and stop here.
2. Add every `ALWAYS` row for the terminal and size. Rows with basis `TON` multiply by cargo weight.
3. Add one empty return per container.
4. Count paid storage days. If there are any, price each day at its own step, then add every `IF_STORAGE` row.
5. Add inspection charges if one is expected.
6. Apply surcharges.

## Outputs

- Four subtotals: handling (step 2 and the `IF_STORAGE` rows), empty return (step 3), storage (the daily charges only) and inspection (step 5).

## Check

Recalculate storage day by day. The number of days priced must equal the number of paid days.
