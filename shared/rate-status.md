# Rate status: what each status, confidence and certainty value means

Every rate row carries one of the values below. The calculator prints it in the Status column of `charges.md`, and lists under "Confirm before billing" every rate whose value is not `BILLED`, `TARIFF` or `PUBLISHED`. Values are in capitals in the CSV files; they are the only vocabulary. Do not add new ones without a row here.

## Terminal rates: `status` in `../terminal-costs/data/*.csv`

| Value | Meaning | Use |
|---|---|---|
| `BILLED` | Seen on an invoice at this price | Quote |
| `TARIFF` | In the terminal's current price list, not yet seen on an invoice | Quote, and say so |
| `CHECK` | Old, undated, or from one unclear case | Estimate only. Confirm first |

Terminals usually raise prices once a year, around July, by 10% to 16%. A `BILLED` or `TARIFF` rate older than 12 months counts as `CHECK`: the calculator downgrades it itself, from `since` or `last_billed`.

### Dates

The calculator compares each terminal rate with the gate-out date, and each published demurrage rate with the return date. The verdict is `fail: Dates: ...`, with the amounts still shown, in two cases:

- **The shipment is older than the rate.** The start is `since`. A rate with only `last_billed` counts from the 1 July before it.
- **The gate-out is after the terminal's next increase**, taken as the first 1 July after its newest rate date.

Line local charges are not compared: their dates are only when each was first seen.

## Empty return by line: `certainty` in `../terminal-costs/data/empty_return_by_line.csv`

| Value | Meaning | Printed as |
|---|---|---|
| `HIGH` | Every case seen went to the same yard at the same price | `BILLED` |
| `MEDIUM` | A usual yard, but a price range or some cases at other yards. The high figure is used | `MEDIUM certainty` |
| `LOW` | No pattern, or one or two cases. The highest figure seen is used | `LOW certainty` |

## Line at a terminal: `evidence` in `../terminal-costs/data/line_terminals.csv`

| Value | Meaning | Use |
|---|---|---|
| `SCHEDULE` | A call was seen on a vessel schedule the terminal or the port published | Suggest the terminal if it is the only one |
| `LISTED` | The terminal lists the line, but no current call was seen | Confirm before use |

## Demurrage rates: `confidence` in `../line-costs/data/demurrage_tariffs.csv`

| Value | Meaning | Use |
|---|---|---|
| `BILLED` | Seen on an invoice at this price, for the days noted | Quote those days |
| `PUBLISHED` | From the line's public tariff, linked in `../line-costs/rules.md` | Quote |
| `LINE_NOTICE` | From a notice the line sent, not public and not yet billed | Estimate. Confirm it is still current |
| `INFERRED` | Worked out from an invoice total, not printed as a daily rate | Estimate. Confirm with the line |

## Whether to quote demurrage: `demurrage_quote` in `../line-costs/data/line_rules.csv`

| Value | What to do |
|---|---|
| `YES` | Quote from the file: the line publishes its tariff |
| `CONFIRM` | Estimate only. Get the line's figure before billing |
| `ASK_LINE` | No rate on file. Ask the line |

## Local charges: `confidence` in `../line-costs/data/local_charges.csv`

| Value | Meaning | Use |
|---|---|---|
| `BILLED` | Seen on an invoice | Quote |
| `NOTICE` | From a document the line sent | Quote, and say so |
| `OLD_LIST` | From an old list | Estimate. Confirm first |

## Whole price lists: `use` in `../tariffs/CONTEXT.md`

`CURRENT` means the list is in force and invoices match it. `CHECK` means it is old, undated, or invoices differ from it. That table is the home of these values.
