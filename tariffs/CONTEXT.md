# tariffs: full price lists by terminal, for charges not in terminal-costs

Use these only when a charge is missing from `../terminal-costs/data/`. If both have it, `terminal-costs` wins.

One file per terminal, import FCL and LCL only. All rates are MXN before IVA. Do not load a whole file: search it by word, or run the `find_tariff` block in `../sql/queries.sql`.

| File | Price list | In force from | `use` |
|---|---|---|---|
| `SSA.csv` | TEC I public promotional rates | 2025-09-26 | `CHECK`: replaced in Sept 2026; prices known to be old were removed |
| `OCUPA.csv` | Public promotional rates | 2026-09-14 | `CURRENT` |
| `FRIMAN.csv` | SSA bonded warehouse for LCL, Manzanillo | 2026-12-01 | `CURRENT` |
| `OFFDOCK.csv` | SSA external empty yard, Manzanillo | 2026-03-17 | `CURRENT` |
| `CONTECON.csv` | Registered rates 2026-2027 | 2026-07 | `CURRENT`: invoices match them exactly |
| `TIMSA.csv` | Quick guide 2026-2027 | 2026, no exact date | `CHECK`: invoices up to Nov 2026 were still lower |
| `ATP.csv` | Registered rates | registered 2025-11-19 | `CURRENT`: invoices match |
| `IPM.csv` | Registered rates; package list | 2026-05-11; 2025-03 | `CURRENT`; packages `CHECK` |
| `ICAVE.csv` | Public rates | not stated | `CHECK` |
| `LCT.csv` | Promotional guide 2025 | 2025-05-26 | `CHECK`: Oct 2026 invoices were higher |
| `APM.csv` | Public rates | 2026-09-28 | `CURRENT`: never billed to us |

## Reading a row

- `tier_from` and `tier_to` are storage days after the free period, tonnes, or hours, as `tier_unit` says. An empty `tier_to` means no upper limit.
- `min_units` is the smallest billable quantity.
- `category` and `unit` were assigned when the lists were read. Trust the text in `service` over them.
- Many lists were read from scans, so descriptions can have small typing errors.
- Surcharges for special cargo are in `../terminal-costs/data/equipment_surcharges.csv`.
