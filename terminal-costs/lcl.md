# LCL: how terminals charge loose cargo

Rates are in `data/lcl_charges.csv`, for SSA and OCUPA at Manzanillo. For other terminals, search `../tariffs/`.

## Rules

1. Billable quantity = the greater of tonnes and cubic metres, rounded up to a whole number, with a minimum of 9.
2. Free storage is 7 days. Day 1 is the **deconsolidation date**, not the day the container touched the floor.
3. Storage = billable quantity x paid days x daily rate. Each day is priced at its own step.
4. Add every `ALWAYS` row, and every `IF_STORAGE` row when at least one day is paid.
5. Dangerous or oversized cargo doubles delivery, inspection and storage, not documentation or administration. SSA billed it this way for dangerous cargo; the rest is from the tariffs. The rows are `LCL_...` in `data/equipment_surcharges.csv`.
6. SSA quotes case by case over 35 t or m3, or for a piece over 3.5 t or with a side over 1.4 m.
7. SSA's printed rule 13 charges every day at the rate of the last step reached. In July 2026 it billed step by step, so step by step is used here.
8. `TON_M3` rows multiply by billable quantity. `EVENT` rows are flat.

## Example

6 m3 and 2 t at OCUPA, 3 paid days, no inspection. The billable quantity is 9.

| Charge | Calculation | MXN |
|---|---|---|
| Documentation | flat | 599.50 |
| Delivery | 9 x 698.69 | 6,288.21 |
| Administration and control | 9 x 135.16 | 1,216.44 |
| Storage | 9 x 3 x 179.85 | 4,855.95 |
| **Total before IVA** | | **12,960.10** |

This example is calculated, not a billed case.
