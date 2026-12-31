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
- A very long stay costs more: from day 60 at SSA and day 70 at OCUPA, counted with the free days, each day carries the `LONG_STAY` surcharge of `data/equipment_surcharges.csv` on top of its rate. SSA prints this rule; for OCUPA confirm it.
- `paid_day_from` and `paid_day_to` count paid days, after the free ones.

Example: on the floor 1 December and out 15 December. The last free day is 7 December, so 8 days are paid. For a 40 ft at SSA: 3 x 3,127.75 + 5 x 4,184.51 = 30,305.80.

## Administration fee

At SSA, OCUPA and CONTECON, the first paid storage day also triggers an administration fee, once per container. OCUPA and SSA print this rule in their tariffs. For CONTECON it comes from the invoices: it was on every shipment with storage and on none without.

So one paid day for a 40 ft at SSA costs 3,127.75 + 4,869.92 = 7,997.67. Leaving this fee out is the easiest way to quote too low.

## Empty return

It is the price of handing the empty container back to the line's yard. It does not always apply. Take the first row that fits:

| Case | Input | Empty return |
|---|---|---|
| Loose cargo | `load: LCL` | None. The consolidator returns the container |
| The container belongs to the shipper | `shipper_owned: yes` | None. It does not go back to the line, and there is no demurrage |
| The client returns it with its own truck | `client_returns_empty: yes` | None for us. Say that a late return creates demurrage at the client's cost |
| The line approved in writing that it is not returned, for example reused for an export | `empty_yard: NONE` | None. Any other charge comes from the line |
| The return instruction names the yard | `empty_yard` | One per container, at that yard's price |
| The line delivers to the door | `move: DOOR_...` | None. The line's truck takes the empty back |
| Inland by rail with the line | `move: CY_RAIL` | Missing until the yard is known: it goes back to an inland yard, and no inland price is on file |
| We collect the full container at the port and return the empty | `move: CY_PORT` | **One per container, always** |

Most imports are the last row: 140 of 152 Manzanillo container shipments (92%) and 24 of 24 at Altamira had an empty return invoice. For the other 12 no invoice was found, which does not prove it was free. The door and rail rows were decided on 31 December 2026; no such case was found on our invoices.

For the price, the line picks the yard and the yard sets the price:

1. If the return instruction names the yard, use `data/empty_return_by_yard.csv`.
2. If not, use `quote_high_mxn` in the line's row of `data/empty_return_by_line.csv`.

It is charged on top of the discharge terminal's costs, even when the yard is that same terminal. The invoice usually comes 2 to 8 days after release, so do not close the cost of a shipment before it. Washing is a separate charge, only if the yard asks for it. A container unloaded inside the terminal pays storage as an empty from that day, with no free days.

`APM`, `LCT` and `ICAVE` have no billed empty return on file. Flag it.

## Size and equipment

- At Manzanillo, size changes only wharfage and storage.
- At `ATP`, `IPM` and `ICAVE`, wharfage depends on weight, in whole tonnes rounded up.
- For size 45, use the `45` rows. At SSA and OCUPA the tariff class is 41 ft and over.
- Surcharges add to the base rate: 100% means the charge doubles. Apply them to storage only where `applies_to` says so.

## Inspections

- `DESYCON` means unloading and reloading the container. `Previo ocular` is visual only.
- A `Previo ocular` at SSA that moves the container also pays two moves. `Previo (visual) with moves` includes them; the two moves are inferred from how the other inspections were billed.
- Packages replace the standard charges they list. Do not add both.
- An inspection usually adds days, so check storage again.
- When customs orders the inspection, a separate stevedoring company also invoices. Its price is not on file.

## Rate status

What `status` and `certainty` mean, and when an old rate drops to `CHECK`, is in [../shared/rate-status.md](../shared/rate-status.md).

## SQL

Use the blocks `release`, `release_by_weight`, `storage` and `admin_fee` in `../sql/queries.sql`. The `admin_fee` block adds every `IF_STORAGE` row for the terminal.
