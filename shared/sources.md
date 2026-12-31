# Sources: which original files each part of the harness came from

You do not need the original files to calculate. They are the evidence behind the rates, and they are kept outside this workspace because some hold client data. Rates checked 31 December 2026.

## Price lists (`terminal charges/Port rates/`)

`source_page` in each file in `tariffs/` is the page number in the PDF below.

| Harness file | Original PDF |
|---|---|
| `tariffs/SSA.csv` | `Tarifas-Manzanillo.pdf`, in force 14 September 2026: https://www.ssamarine.mx/assets/pdf/Tarifas-Manzanillo.pdf. The rows come from the consolidated rate file; the headings and rules were checked in the PDF on 31 December 2026 |
| `terminal-costs/data/line_terminals.csv` | Vessel schedules and terminal line lists: links and dates in the Sources table of `terminal-costs/line-terminals.md` |
| `tariffs/OCUPA.csv` | `CONFIGURACIONES_Plantillas_PUBLICDOCS_2026-09-14 TM Tarifa publica promocional...pdf` |
| `tariffs/FRIMAN.csv` | `CONFIGURACIONES_Plantillas_PUBLICDOCS_2026.11.25. LCL Tarifa promocional RE.pdf` |
| `tariffs/OFFDOCK.csv` | `2026.03.17 Tarifas Maniobras-Patio Externo ING.pdf`; same content in `2026.03.17 ZLO-Off Dock Rates.pdf` |
| `tariffs/CONTECON.csv` | `Of.-No.-2890-2026-Registro-de-Tarifas-CMSA-2026-2027-solo-tarifas (1).pdf` |
| `tariffs/TIMSA.csv` | `96851PTUswxoK1EagjxoGNW7HcW9mUUlG7ifp4lQ.pdf` |
| `tariffs/APM.csv` | `Tarifas aplicables a clientes y usuarios de APM Terminals Lazaro Cardenas Septiembre 2026.pdf` |
| `tariffs/LCT.csv` | `Tarifas-guia-de-Promocion-2025.pdf` |
| `tariffs/ICAVE.csv` | `TARIFASACTUALIZADASICAVE.pdf` |
| `tariffs/ATP.csv` | `Tarifas_Registradas_2026_con_Adendum.pdf` |
| `tariffs/IPM.csv` | `Tariffas_IPM_2026_completo.pdf`; packages from `Paquetes092025.pdf` |

Not used: `2026.07.01 Tarifas Maniobras-TEC ING.pdf` and `2026.07.01 Tarifas Maniobras-TM ING.pdf` (legal maximum rates, never billed), and `Tarifas_ATP3.pdf` (2024, replaced).

## Rates and rules

| Harness file | Came from |
|---|---|
| `terminal-costs/data/`, rows `BILLED` | `Terminal invoices 2024-2026.xlsx`: 671 terminal invoices. Depot and wash prices come from the terminal charges guide |
| `terminal-costs/data/`, rows `TARIFF` | The price lists above. The SSA tariff of 14 September 2026 was read online; that PDF is not in the folder. OCUPA's long stay surcharge comes from the terminal charges guide |
| `terminal-costs/rules.md`, `terminal-costs/lcl.md` | The terminal charges guide, corrected against the invoices and price lists |
| `line-costs/data/demurrage_tariffs.csv` | `Demurrage quoting files/demurrage_tariffs.csv`: same current rates, without the expired ones |
| `line-costs/data/line_rules.csv`, `line-costs/rules.md` | `demurrage-guide.md` and `demurrage_line_rules.csv`, corrected against the invoices |
| `line-costs/data/local_charges.csv`, `BILLED` | `Carrier invoices 2025-2026/`: 150 PDFs. ZIM comes from a pre-invoice that is not in that folder |
| `line-costs/data/local_charges.csv`, `NOTICE` and `OLD_LIST` | `import_local_charges.csv`, which quotes notices sent by the lines |
| `checks/cases.csv` | Amounts from those invoices and from `demurrage_history.csv`, without client data |
| `shared/charge-items.md` | The charge catalog export of 30 December 2026, 37 emailed sea quotes, 52 sea invoices and 11 reconciliations |

## What was corrected

The old guides and CSV files still have these errors. If they disagree with the harness, the harness is right.

- CMA CGM inspection fee, USD 90: per container, not per BL.
- TIMSA release: a charge of MXN 2,400 was missing.
- IPM: handling and storage updated to the registration of 11 May 2026.
- ATP storage: the second step runs from paid day 16 to 45, not 16 to 30, at the current price.
- CONTECON DESYCON: the price is the same for 20 and 40 ft; the difference was the date.
- IVA per line was missing from the local charges.
- Ordinary loose cargo rates were tagged as dangerous goods, because "minimo" contains "imo".

## What is only in the originals

- Export, vehicle, bulk, breakbulk and vessel rates.
- Legal maximum rates for SSA and OCUPA.
- Most past prices, needed to check an old quote or invoice.
- The full application rules printed in each price list.
- The invoices: client, shipment, container and fiscal data.
