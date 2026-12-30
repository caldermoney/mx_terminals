# web: the calculator as a page that runs in the browser

One job: give the same result as `python _tools/calculate.py` to someone with a browser and no Python.

## Inputs

- Reference (every run): `index.html`, the form, written by hand
- Reference (every run): `bundle.js`, generated: the calculator, the SQL and every rate CSV as one JavaScript object

## Process

1. After any change to a CSV, `_tools/calculate.py`, `sql/build_db.py` or `sql/queries.sql`, run `python _tools/build_web.py` from the workspace root. It rewrites `bundle.js`.
2. Open `index.html`. It loads Pyodide and runs the calculator on the form's values.

## Outputs

- `bundle.js`. Do not edit it: change the source files and rebuild.

## Check

The first line of `bundle.js` carries the build date. If a rate file is newer than that date, the page is stale: rebuild.
