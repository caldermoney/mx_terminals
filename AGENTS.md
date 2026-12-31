# Import charges: how to calculate port terminal and shipping line costs in Mexico

This workspace lets any AI model work out what a sea import costs at the port terminal and at the shipping line. It covers full containers (FCL) and loose cargo (LCL). It does not cover export, ocean freight, origin charges, trucking or customs duties. When the rates were last checked is in [shared/sources.md](shared/sources.md).

## Where things live

| Folder | What it holds |
|---|---|
| `shipments/` | One folder per shipment: its data, its charges, its check |
| `terminal-costs/` | Port terminal: handling, storage, empty return, inspections, LCL |
| `line-costs/` | Shipping line: demurrage and local charges |
| `shared/` | Charge items, quoting policy, rate status values, glossary, open questions, sources |
| `tariffs/` | Full price lists by terminal, for charges not found in the folders above |
| `sql/` | The calculations as SQL, and the script that loads the CSV files |
| `checks/` | Real billed amounts, without client data, to test the rates |
| `_templates/` | The blank shipment form |
| `_tools/` | The calculator, the link checker, and the script that bundles the web page |
| `web/` | The calculator as a web page: a form that runs `calculate.py` in the browser. Rebuild with `python _tools/build_web.py` after a rate changes |

## Where to go

| Task | Read |
|---|---|
| Calculate the charges of a shipment, FCL or LCL | [shipments/CONTEXT.md](shipments/CONTEXT.md) |
| Do it by hand, or see the order of the calculation | [CONTEXT.md](CONTEXT.md), then both cost folders |
| Terminal handling or storage | [terminal-costs/CONTEXT.md](terminal-costs/CONTEXT.md) |
| Demurrage, detention or line charges | [line-costs/CONTEXT.md](line-costs/CONTEXT.md) |
| A charge you cannot find | [tariffs/CONTEXT.md](tariffs/CONTEXT.md) |
| Write or check a quote | [shared/charge-items.md](shared/charge-items.md) |
| A rate changed | [checks/CONTEXT.md](checks/CONTEXT.md) |
| What a rate status means | [shared/rate-status.md](shared/rate-status.md) |
| A Spanish term | [shared/glossary.md](shared/glossary.md) |
| Where a rate came from | [shared/sources.md](shared/sources.md) |

## Rules that always apply

1. Never invent, average or borrow a rate. If no row covers the case, say the rate is missing. Beside it, show the most expensive rate on file of the same category, marked as reference and outside the totals.
2. `ASK` means unknown. It is not zero.
3. Keep terminal storage, line demurrage and line local charges as three separate items.
4. Terminal charges are in MXN. Line charges are in USD. Convert only with an exchange rate the user gives.
5. Show amounts before IVA, and IVA on its own line.
6. Show the status of each rate used. The result is an estimate, settled at the real invoice.

## Where this workspace departs from the method

- No YAML frontmatter: the labels live in CSV columns (`status`, `applies`, `confidence`) and in the one verdict line of each `check.md`.
- `check.md` has no heading: its first line is `pass` or `fail: <why>`, so a script can read it.
- The check scripts live in `checks/` and the database loader in `sql/`, not in `_tools/`: each is the command of the step it sits in, run from the workspace root.
