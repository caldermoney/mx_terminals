# line-costs: calculate what the shipping line charges

One job: from line, container, free days and dates, produce local charges and demurrage in USD before IVA.

## Inputs

- Working (this run): the answers listed in `../CONTEXT.md`
- Reference (every run): `rules.md`
- Reference (every run): `data/line_rules.csv`
- Reference (every run): `data/local_charges.csv`
- Reference (every run): `data/demurrage_tariffs.csv`

Read only the rows of the line you need.

## Process

1. Local charges: add the line's `ALWAYS` rows that match the equipment. Multiply `CONTAINER` rows by the number of containers and `BL` rows by the number of BLs.
2. Read `demurrage_quote` in `data/line_rules.csv`. If it is `ASK_LINE`, there is no rate: say so and stop the demurrage part.
3. Count demurrage days from day 1, as in `rules.md`.
4. Price each day after the free days at the rate for its day number.

## Outputs

- Two subtotals: local charges and demurrage. Show demurrage step by step, for example 3 x 160 + 2 x 180.

## Check

The number of days priced must equal the number of late days. If it is lower, some days have no rate: report them.
