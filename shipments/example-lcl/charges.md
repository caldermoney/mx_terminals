# example-lcl: estimated terminal and line charges

Generated 2026-12-30 by `_tools/calculate.py` from [input.md](input.md). Do not edit: change the input and run it again.

## Totals

| | MXN | USD |
|---|---:|---:|
| Terminal handling | 8,104.15 | 0.00 |
| Terminal storage | 4,855.95 | 0.00 |
| **Total before IVA** | **12,960.10** | **0.00** |
| IVA | 2,073.62 | 0.00 |
| **Total with IVA** | **15,033.72** | **0.00** |

## Days

| Count | Day 1 | Free days | Last free day | Until | Days charged |
|---|---|---:|---|---|---:|
| Terminal storage | 2026-12-01 | 7 | 2026-12-07 | 2026-12-10 | 3 |

Billable quantity: 6.000 m3 and 2.000 t: billed as 9 (the greater, rounded up, minimum 9).

## Detail

### Terminal handling

| Item | Quantity | Rate | Amount | Currency | IVA | Status | Rate date |
|---|---:|---:|---:|---|---|---|---|
| Administration and control | 9 t or m3 | 135.16 | 1,216.44 | MXN | 16% | BILLED | 2026-09-10 |
| Documentation | 1 event | 599.50 | 599.50 | MXN | 16% | BILLED | 2026-09-09 |
| Delivery | 9 t or m3 | 698.69 | 6,288.21 | MXN | 16% | BILLED | 2026-09-09 |

### Terminal storage

| Item | Quantity | Rate | Amount | Currency | IVA | Status | Rate date |
|---|---:|---:|---:|---|---|---|---|
| Storage, paid days 1-15 | 27 t or m3 x day | 179.85 | 4,855.95 | MXN | 16% | BILLED | 2026-09-10 |

## Assumptions

- LCL: the consolidator holds the container, so there is no empty return or line demurrage here. Its own charges (collect, deconsolidation) are on its invoice, not in these rates.

This is an estimate, settled at the real invoice.
