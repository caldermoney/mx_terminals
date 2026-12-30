# checks: test the rates against amounts really billed

One job: prove that the CSV rates still give the right amounts.

## Inputs

- Reference (every run): `cases.csv`

`cases.csv` holds 45 past charges with no client, shipment or invoice data. `days_charged` is late days for demurrage and paid days for storage. Amounts are before IVA.

## Process

1. Edit the rate in the CSV file. Update `since`, `last_billed` and the status in the same row.
2. Run `python checks/run_checks.py` from the workspace root.
3. Run `python checks/run_shipment_checks.py`: whole shipments through the calculator, against the worked examples in the rules.
4. If a case fails because the price really changed, replace it with a new billed amount.

## Outputs

- One pass or fail line for each case, on screen, from each script.

## Check

The last line of each script says that all cases pass.

## Limits

The billed cases cover common dry containers and two open top cases. They do not test reefers, dangerous goods, LCL, inspections, APM, LCT or IPM.
