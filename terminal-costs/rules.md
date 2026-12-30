# Terminal rules: when each charge applies to a full container

Rates are in `data/`. This file says when to use them.

## Terminals

| Code | Terminal | Port |
|---|---|---|
| `SSA` | SSA Mexico, TEC I | Manzanillo |
| `OCUPA` | SSA multipurpose terminal (OCUPA, "TM") | Manzanillo |
| `CONTECON` | Contecon, TEC II | Manzanillo |
| `TIMSA` | Hutchison TIMSA | Manzanillo |
| `ATP` | Altamira Terminal Portuaria | Altamira |
| `IPM` | Infraestructura Portuaria Mexicana | Altamira |
| `ICAVE` | Hutchison ICAVE | Veracruz |
| `LCT` | Hutchison LCT | Lazaro Cardenas |
| `APM` | APM Terminals | Lazaro Cardenas |

There are no rates for CICE (Veracruz) or Hutchison EIT (Ensenada).

If the terminal is not known at Manzanillo, SSA, OCUPA and CONTECON differ by less than 1% on release charges. Their storage and administration fees differ more, so show a range for those.

## Storage days

Seven free calendar days for sea imports (Ley Aduanera, article 15, fraction V). The floor date is day 1.

```
last_free_day = floor_date + 6
paid_days     = max(0, gate_out_date - floor_date + 1 - 7)
```

- Use the floor date, not the vessel's berthing date. They can be days apart.
- Weekends and holidays count. A part day counts as a full day.
- OCUPA cuts each day at the hour the container entered. Leaving after that hour adds a day.
- Each paid day is charged at its own step. Eight days at SSA are 3 at the first rate and 5 at the second, not 8 at the second.
- `paid_day_from` and `paid_day_to` count paid days, after the free ones.

Example: on the floor 1 December and out 15 December. The last free day is 7 December, so 8 days are paid. For a 40 ft at SSA: 3 x 3,127.75 + 5 x 4,184.51 = 30,305.80.

## Administration fee

At SSA, OCUPA and CONTECON, the first paid storage day also triggers an administration fee, once per container. OCUPA prints this rule in its tariff. For SSA and CONTECON it comes from the invoices: it was on every shipment with storage and on none without.

So one paid day for a 40 ft at SSA costs 3,127.75 + 4,869.92 = 7,997.67. Leaving this fee out is the easiest way to quote too low.

## Empty return

Add one per container in every quote. The line picks the yard and the yard sets the price.

1. If the return instruction names the yard, use `data/empty_return_by_yard.csv`.
2. If not, use the line's row in `data/empty_return_by_line.csv`.
3. Leave it out only if the client returns the container. Then say that a late return creates demurrage at the client's cost.

`APM`, `LCT` and `ICAVE` have no billed empty return on file. Flag it.

## Size and equipment

- At Manzanillo, size changes only wharfage and storage.
- At `ATP`, `IPM` and `ICAVE`, wharfage depends on weight.
- For size 45, use the `45` rows. At SSA and OCUPA the tariff class is 41 ft and over.
- Surcharges add to the base rate: 100% means the charge doubles. Apply them to storage only where `applies_to` says so.

## Inspections

- `DESYCON` means unloading and reloading the container. `Previo ocular` is visual only.
- Packages replace the standard charges they list. Do not add both.
- An inspection usually adds days, so check storage again.
- When customs orders the inspection, a separate stevedoring company also invoices. Its price is not on file.

## Rate status

| Status | Meaning | Use |
|---|---|---|
| `BILLED` | Seen on an invoice at this price | Quote |
| `TARIFF` | In the terminal's current price list, not yet seen on an invoice | Quote, and say so |
| `CHECK` | Old, undated, or from one unclear case | Estimate only. Confirm first |

Terminals usually raise prices once a year, around July, by 10% to 16%. Treat a rate older than 12 months as `CHECK`.

## SQL

Use the blocks `release`, `release_by_weight`, `storage` and `admin_fee` in `../sql/queries.sql`. The `admin_fee` block adds every `IF_STORAGE` row for the terminal.
