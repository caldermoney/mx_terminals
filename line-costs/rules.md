# Shipping line rules: demurrage and local charges

## Demurrage (demoras)

What the line charges when its container is not returned empty within the free days. In Mexico the lines count time inside and outside the port as one period. Some invoices call it detention. Treat it as the same charge.

It is not terminal storage. Both can run at the same time:

| | Demurrage | Terminal storage |
|---|---|---|
| Charged by | Shipping line, USD | Terminal, MXN |
| Free days | Set by the line in each booking | 7, by law |
| Stops when | The empty is returned | The full container leaves the terminal |

It does not apply to shipper-owned containers (SOC).

### Counting days

1. Day 1 is usually the discharge date. `day_1_is` in `data/line_rules.csv` shows the exceptions.
2. Free days are calendar days. Use the number in the booking confirmation. If there is none, use `standard_free_days` and say so.
3. Last free day = day 1 + free days - 1. Charges start the next day.
4. The day the empty is received is charged.

### Extra free days do not restart the scale

The rate depends on the day number **counted from day 1**. With 21 free days, the first charged day is day 22 and it pays the day-22 rate.

```
first = free_days + 1
last  = (empty_return_date - day_1) + 1
total = sum of the rate for each day from first to last, x containers
```

Example: Maersk, 40 ft dry, 21 free days, 4 days late. Days 22 to 25 at 200 = USD 800. Starting the scale again at 160 would be wrong.

This is confirmed by invoices for Maersk, MSC and Emirates. For other lines, apply it and say it is assumed.

### Choosing the row in `data/demurrage_tariffs.csv`

- `equipment` and `sizes_ft` can list several values separated by `|`.
- `ALL` in `move` covers every move. `CY` covers both `CY_` moves. `DOOR` covers both `DOOR_` moves.
- An empty `day_to` means "and every day after".
- Several lines have no rows for the early days, because those rates were never seen. Do not fill the gap.

| `demurrage_quote` | What to do |
|---|---|
| `YES` | Quote from the file: the line publishes its tariff |
| `CONFIRM` | Estimate only. Get the line's figure before billing |
| `ASK_LINE` | No rate on file. Ask the line |

## Local charges (gastos locales)

Fixed import charges in `data/local_charges.csv`, separate from demurrage.

- `basis` decides the multiplication: `BL` once per bill of lading, `CONTAINER` once per container.
- `applies`: `ALWAYS` is part of every quote. `SOMETIMES` goes in as a possible extra. `OPTIONAL`, `IF_EVENT` and `IF_PORT_...` only when the case fits.
- `iva_pct` differs by line: 0 when the foreign company invoices, 16 when the Mexican one does.
- `confidence`: `BILLED` was seen on an invoice, `NOTICE` comes from a document sent by the line, `OLD_LIST` must be confirmed.
- MSC, Yang Ming and PIL may invoice in MXN at their own rate of the day.
- `container_guarantee` in `data/line_rules.csv` is a refundable deposit. Show it apart from the costs.

Example: CMA CGM, 2 x 20 ft open top on 1 BL. 50 + 2 x (90 + 39 + 9) = USD 326.

## SQL

Use the blocks `local_charges` and `demurrage` in `../sql/queries.sql`.

## Published tariffs

- Maersk: https://www.maersk.com/local-information/latin-america/mexico/import
- Hapag-Lloyd: https://www.hapag-lloyd.com/content/dam/website/downloads/detention_demurrage/Mexico_Detention_Demurrage_Imp_02_27_2026.pdf
- ONE: https://cms-resources-la.one-line.com/sites/latinamerica/files/2026-03/DETENTION%20RATES%20Impo%20y%20Expo%20Abril%202026.pdf
- Emirates: https://www.emiratesline.com/wp-content/uploads/2026/06/ESL-Mexico-Import-DD_15-July-2026.pdf

Check them again at least every quarter.
