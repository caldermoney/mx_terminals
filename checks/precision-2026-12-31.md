# Audit and quote precision, 31 December 2026

How close the calculator's quotes come to what was really billed, and what the ICM audit found. No client, shipment or invoice identifiers are included. Amounts are before IVA. The problems found were fixed the same day; see "Problems found, and what was done". The precision tables did not change, except where a row says so.

## Precision

"Exact" means within 0.01%.

| What was tested | Sample | Result |
|---|---|---|
| Container charges, real storage days known, first invoice from 8 July 2026 | 34 shipments, 5 terminals | 30 exact, 2 within 0.04%, 2 too high (+7.6%, +10.6%) |
| Loose cargo at current prices, SSA and OCUPA | 6 shipments | 5 exact, 1 at -1.9% |
| Dangerous loose cargo, SSA | 1 shipment | Was -10.4%. After the fix delivery, inspection and storage double, as billed; at today's prices the result is 6.6% above that bill of April and May |
| Demurrage, all usable past cases | 22 cases | 20 exact, 2 too high (+1.4%, +2.7%) |
| Empty return by shipping line | 10 containers | 1 exact, the rest too high, average +577. Kept on purpose: the higher figure is quoted |
| Prices known 30 days before the first invoice | 127 shipments since March 2025 | 90 exact, 118 within 10%, worst 15%, average -2.0% |
| Prices known 60 days before | 119 shipments | 76 exact, 106 within 10%, worst 15%, average -2.6% |

The first two rows mostly prove the arithmetic and the transcription, because the workspace took its rates from these same invoices. The last two rows are the fair test of prediction: each shipment was priced only with prices billed earlier. Their errors are almost all quotes that came out low because a terminal raised its prices in between.

The two container misses are stays billed before the storage increase of 14 September 2026. Both now return `fail: Dates`. So do 3 of the other 32, which were exact: the check is cautious.

### What a quote misses

31 complete Manzanillo shipments, July to December 2026, all terminal charges plus an assumed 5,000 empty return per container on both sides:

| Method | Total against billed | Shipments more than 10% low |
|---|---:|---:|
| Old flat: 14,500 + 3 days at 2,800 | -20.1% | 10 |
| Old flat: 14,500 + real days at 2,800 | -32.0% | 17 |
| Calculator, real days, no inspection or extras | -21.4% | 6 |
| Calculator, zero storage days | -47.5% | 16 |
| Calculator, real days and extras | +0.6% | 0 |

- The old three-day estimate looks close in total only because large errors cancel: it was more than 10% high on 16 other shipments.
- With no inspection or extras, 22 of 22 were exact. The other 9 carried the whole shortfall.
- In 2026, 41 of 74 Manzanillo shipments paid storage and 35 of 74 had an inspection, cleaning or other extra. When there was one, the median was 8,437 per container; the middle half ran from 1,479 to 11,411.
- One paid day on a 40 ft at SSA adds 7,997.67, because it triggers the administration fee.

### Precision to state on a quote

| Case | Expect |
|---|---|
| SSA, OCUPA, CONTECON or ATP; dates known; no inspection | Within 1% |
| Same, but the cargo arrives after the terminal's next increase (usually July) | 10% to 15% low |
| Storage days or inspection not known | No single figure is reliable. Show a range |
| TIMSA | 2 of 2 exact since September; the new guide is 7% to 23% higher |
| ICAVE, LCT | 1 shipment each, exact, but that shipment set the rates. Not proven |
| IPM, APM | Not proven: no invoice at current prices |
| Demurrage: Maersk, Hapag-Lloyd, Emirates | 10 of 12 exact against public tariffs |
| Demurrage: MSC, CMA CGM, ZIM, Yang Ming, COSCO, Sinotrans | 10 of 10 exact, but the rates come from those bills. Estimate only |
| Demurrage: ONE | Public tariff, never billed to us |
| Demurrage: Evergreen, T.S. Lines, Wan Hai, HMM | No rate. PIL has a notice only, with no complete case to test |

## Problems found, and what was done

| # | Problem | Now |
|---|---|---|
| 1 | Wrong dates passed: a March 2025 and an August 2027 shipment both returned `pass` | Fixed. Both return `fail: Dates`. The rule is in `shared/rate-status.md` |
| 2 | `tariffs/SSA.csv` was the 2025 list: 66 of 75 rows had an old price | Replaced with the list of 14 September 2026, 108 rows. Reefer connection by step, 45 ft wharfage, loose cargo from paid day 46 and previo with moves updated |
| 3 | Very long stays were too low | Fixed. SSA's tariff, rule 5.3.4, adds 200% to daily storage from day 60 of the stay. OCUPA uses day 70, from the terminal guide: confirm |
| 4 | Editing the line on the web page replaced a terminal chosen by hand | Fixed and tested in the browser |
| 5 | Maersk's empty return was quoted at 5,750 when all 5 traced since May cost 5,000 | Kept at 5,750 by decision, so a return to CIMA is covered. Expect about 750 too much when it goes to SSA |
| 6 | Dangerous loose cargo at SSA had evidence that was not used | Fixed: delivery, inspection and storage double at SSA and OCUPA |
| 7 | Two Hapag-Lloyd cases from 2025 were left out without a note | Noted in `checks/CONTEXT.md` |
| 8 | Wharfage by weight was not rounded up; all 30 billed lines use whole tonnes | Fixed |
| 9 | Six lines had a terminal but were refused | Accepted. Their local charges and demurrage are reported as missing |
| 10 | Freight and origin charges were not declared out of scope | Stated in `AGENTS.md` |
| 11 | A shipper-owned container was still charged an empty return. The first audit missed this | Fixed |

## When the empty return applies

It does not always apply. The cases are in `terminal-costs/rules.md`, under Empty return, and the calculator follows them. The evidence:

- 140 of 152 container shipments at Manzanillo since late 2024 (92%) and 24 of 24 at Altamira had an empty return invoice. For the other 12, no invoice was found; that does not prove it was free.
- The yard is often not the discharge terminal, and the invoice usually comes 2 to 8 days after release.
- No door or rail case was found on our invoices. Decided on 31 December 2026: at the door the line's truck takes the empty back, and by rail it goes to an inland yard.

## ICM audit

The structure holds. The problems above are in the data and the checks, not in the folders.

| Test | Result |
|---|---|
| Entry file is small and only routes | Pass: 48 lines |
| Each working folder states inputs, process, outputs and check | Pass |
| Links and input paths resolve | Pass: 59 checked, 0 broken |
| A step loads under about 8,000 tokens | Pass: about 1,100 for a shipment, 4,300 for terminal costs, 4,700 for line costs |
| Generated files are current | Pass: the web bundle and the shipment outputs rebuild the same, apart from the date |
| Departures from the method are explained | Pass |
| One home per fact | Weak: the line and terminal pairs are in both `line-terminals.md` and `line_terminals.csv`. All 71 agree, and `run_checks.py` now checks it |
| The check proves what it says | Weak: the calculator and the SQL read the same CSV files, so `pass` means complete and consistent, not that the rates are current |
| Status is on disk | One gap: `shipments/2026-12-01-mzo-ssa-40hc-ret17/` is not committed, and the rule says shipments are |

## Tests run

| Test | Result |
|---|---|
| `checks/run_checks.py` | 45 of 45 pass |
| `checks/run_shipment_checks.py` | All pass: 58 cases |
| Random dry-container shipments, recalculated by separate code, with every move, yard and return option and stays up to 100 days | 3,000: no mismatch, no crash |
| Unusual or invalid inputs | 24: no crash; unusable values were refused or reported |
| Web page against the script | 4 shipments before the fixes: same totals. After them, 5 more cases in the browser gave the expected result, before Maersk's empty return went back to 5,750 |
| Administration fee charged only with paid storage | True in all 2024-2026 shipments at SSA (27 with storage), CONTECON (32) and OCUPA (16) |
| Demurrage and local charge tables against the shared files | Same current rates. CMA CGM differs on purpose: the workspace charges its USD 90 fee per container, from invoices |

## Limits

- Shipments were rebuilt from terminal invoices. Storage days come from the billed quantity, so the day count itself was not tested, except on the one shipment with known dates, where it matched.
- Six terminal bills from the July to December period were left out of the container row because a normal release line was missing. Two of them are one container moved from SSA to OCUPA, a case the calculator cannot represent.
- Line local charges were compared with the shared list only. The line invoices were not in the shared files.
- Reefers, dangerous containers and flat racks have no billed case at current prices.
