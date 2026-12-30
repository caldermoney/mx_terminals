# sql: the calculations as SQL, run against the CSV files loaded into one database

One job: give each calculation a second, independent form, so `checks/` can compare the calculator with it.

## Inputs

- Reference (every run): `queries.sql`, one block per calculation, named `-- name:`
- Reference (every run): every CSV in `../terminal-costs/data/`, `../line-costs/data/` and `../tariffs/`

## Process

1. Run `python sql/build_db.py` from the workspace root. It loads every CSV as a table of the same name into `charges.db`.
2. Run a block from `queries.sql` with its `:parameters`. The blocks are `storage`, `admin_fee`, `release`, `release_by_weight`, `demurrage`, `local_charges` and `find_tariff`.

## Outputs

- `charges.db`, generated and ignored by git. Edit the CSV files, never the database.

## Check

`python checks/run_checks.py` runs the five price blocks against billed amounts. `_tools/calculate.py` compares its own totals with these blocks on every shipment and writes the verdict in that shipment's `check.md`.

`build_db.py` lives here, not in `_tools/`, because it is the command of this step. `AGENTS.md` lists this departure from the method.
