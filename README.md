# Mexican port import charges calculator

Estimates what a sea import costs at the port terminal and at the shipping line in Mexico, for full containers (FCL) and loose cargo (LCL).

Give it one shipment's dates and cargo. It returns terminal handling, storage, empty return, line local charges and demurrage. Each rate shows where it came from and how far to trust it.

> **These are estimates, not quotes.** The final amount is the terminal's or the line's invoice. Rates were last checked on the date in [shared/sources.md](shared/sources.md).

## Quick start

You need Python 3 and nothing else: the scripts use only the standard library. Run every command from the repository root. If `python3` is not found, use `python`.

```bash
git clone https://github.com/caldermoney/mx_terminals.git
cd mx_terminals
python3 _tools/calculate.py shipments/examples/fcl
```

The example is one 40 ft high cube with Maersk at SSA Manzanillo. It prints:

```text
MXN 50,991.16 and USD 2,195.00 before IVA -> shipments/examples/fcl/charges.md
pass
```

The full breakdown is in [charges.md](shipments/examples/fcl/charges.md). There is also an [LCL example](shipments/examples/lcl/charges.md).

## Calculate a shipment

1. Copy the blank form:

   ```bash
   cp -r _templates/shipment shipments/2026-12-15-my-shipment
   ```

2. Fill in `input.md` in the new folder. Leave blank what you do not know. Never write a client name: shipment folders are committed to git.

3. Run the calculator:

   ```bash
   python3 _tools/calculate.py shipments/2026-12-15-my-shipment
   ```

It writes two files beside the form:

| File | What it holds |
|---|---|
| `charges.md` | Totals, days charged, each charge with its rate status, and what to confirm |
| `check.md` | `pass`, or `fail: <why>` |

A `fail` means that a rate or an input is missing, or that the rates on file do not match the shipment's dates. Do not use that total as final. A `pass` can still list rates to confirm.

## Use it in the browser

The same calculator runs as a web page, in Spanish. Start a local server:

```bash
python3 -m http.server 8765 -d web
```

Then open <http://localhost:8765>. The page needs an internet connection to load [Pyodide](https://pyodide.org), which runs Python in the browser.

## Use it with an AI assistant

Open the repository in Claude Code, Gemini CLI or another coding agent and describe the shipment. The agent instructions are in [AGENTS.md](AGENTS.md); `CLAUDE.md` and `GEMINI.md` point to it.

## What it covers

| Port | Terminals |
|---|---|
| Manzanillo | SSA, OCUPA, CONTECON, TIMSA |
| Lázaro Cárdenas | APM, LCT |
| Altamira | ATP, IPM |
| Veracruz | ICAVE |

- LCL rates cover only SSA and OCUPA.
- Shipping lines are in [line_rules.csv](line-costs/data/line_rules.csv). Some have no rates on file yet.
- Export, ocean freight, origin charges, trucking and customs duties are not covered.
- Known gaps are in [shared/open-questions.md](shared/open-questions.md).

## How to read the result

- Terminal charges are in MXN and line charges in USD. They are combined only if you give an exchange rate.
- Amounts are before IVA (Mexican VAT), which has its own line.
- A missing rate is reported as missing, never guessed.
- Each status, such as `BILLED` or `CHECK`, is explained in [shared/rate-status.md](shared/rate-status.md).
- Spanish terms are in the [glossary](shared/glossary.md).

## Repository layout

| Folder | What it holds |
|---|---|
| `shipments/` | One folder per shipment, and the worked examples |
| `terminal-costs/`, `line-costs/` | The rules and the rates the calculator uses |
| `tariffs/` | Full terminal price lists, for less common charges |
| `shared/` | Rate statuses, glossary, sources and open questions |
| `sql/` | The same calculations in SQL, used to cross-check the results |
| `checks/` | Tests against amounts really billed |
| `web/` | The browser version |
| `_tools/`, `_templates/` | The scripts and the blank shipment form |

## Update a rate

1. Edit the CSV file, including the row's date and status. See [checks/CONTEXT.md](checks/CONTEXT.md).
2. Run the checks. All must pass:

   ```bash
   python3 checks/run_checks.py
   python3 checks/run_shipment_checks.py
   python3 _tools/links.py
   ```

3. Rebuild the web page's data:

   ```bash
   python3 _tools/build_web.py
   ```

4. Commit the CSV file and `web/bundle.js` together.
