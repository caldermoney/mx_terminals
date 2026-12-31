# Full shipment cost: what to ask, the order, and what to hand back

To calculate a shipment, use [shipments/CONTEXT.md](shipments/CONTEXT.md): a script does the steps below. Follow them by hand only when Python is not available.

## Ask for these first

| Input | Needed for |
|---|---|
| Shipping line | Everything at the line, and the empty-return yard |
| Port and terminal | Terminal costs. If the user gives the line and port but not the terminal, pick it by the rules in `terminal-costs/line-terminals.md` |
| Container type, size and quantity | Everything. 40 HC counts as 40 |
| Dangerous, oversized or refrigerated cargo | Surcharges |
| Move: `CY_PORT`, `CY_RAIL`, `DOOR_TRUCK` or `DOOR_RAIL` | Demurrage, and whether the empty return applies. Use `CY_PORT` if collected at the port |
| Who returns the empty, where, and whether the container is the shipper's own | Empty return. The cases are in `terminal-costs/rules.md` |
| Free days in the booking confirmation | Demurrage. These are the shipping line's days, often 21 from Asia and 14 from Europe, but not always: read the booking. The 7 storage free days are separate, fixed by the customs law |
| Floor date: the day the container touched the ground | Both day counts |
| Planned gate-out date | Storage |
| Planned empty-return date | Demurrage. If unknown, use delivery date + 1 day |
| Cargo weight in tonnes | Wharfage at Altamira and Veracruz |
| Inspection expected, and which kind | Inspection charges |

If something is missing, ask. If the user wants an estimate anyway, state each assumption.

## Order

1. Terminal costs: follow [terminal-costs/CONTEXT.md](terminal-costs/CONTEXT.md).
2. Line costs: follow [line-costs/CONTEXT.md](line-costs/CONTEXT.md).
3. If the result goes to a client, name each line with [shared/charge-items.md](shared/charge-items.md) and apply [shared/quoting-policy.md](shared/quoting-policy.md).

## Output

One table with these columns: item, quantity, rate, amount, currency, IVA, rate status, rate date.

Group the rows under these headings: terminal handling, empty return, terminal storage, inspection if any, line local charges, line demurrage. Then give one total for MXN and one for USD. End with the assumptions and with any charge that has no rate.

## Check

Before answering, confirm that:

- The storage days and the demurrage days were counted separately.
- Every container was multiplied, and per-BL charges were not.
- The rates belong to the shipment's dates: see "Dates" in [shared/rate-status.md](shared/rate-status.md).
- Each `CHECK`, `CONFIRM` or `ASK` rate is flagged to the reader.
