# web: the calculator as a page that runs in the browser

One job: give the same result as `python _tools/calculate.py` to someone with a browser and no Python.

## Inputs

- Reference (every run): `index.html`, the form, written by hand
- Reference (every run): `es.js`, the Spanish for what the calculator writes in English, written by hand
- Reference (every run): `bundle.js`, generated: the calculator, the SQL and every rate CSV as one JavaScript object

## Process

1. After any change to a CSV, `_tools/calculate.py`, `sql/build_db.py` or `sql/queries.sql`, run `python _tools/build_web.py` from the workspace root. It rewrites `bundle.js`.
2. After changing a message in `_tools/calculate.py` or a charge name in a CSV, change its Spanish in `es.js`. A text with no entry shows in English.
3. Open `index.html`. It loads Pyodide and runs the calculator on the form's values.

## Look and voice

The page follows the Transvecto brand guide for internal tools. Its official source is `BRAND.md` in the Mi Aduanal repo, which wins if the two differ. What matters most here:

- Orange only on `Calcular`, the active tab and the focus ring. Status colours only in the pills, with black text.
- Inter only, and no Mi Aduanal logo.
- Screen text in Mexican Spanish, with "tú", and dates as `10 dic 2026`. The values the form sends to the calculator stay in English.

## Outputs

- `bundle.js`. Do not edit it: change the source files and rebuild.

## Check

The first line of `bundle.js` carries the build date. If a rate file is newer than that date, the page is stale: rebuild.
