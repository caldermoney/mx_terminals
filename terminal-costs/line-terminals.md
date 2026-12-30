# Shipping line → terminal (Mexico)

Checked: 2026-12-30. Container services only. Covers the ports in `data/standard_charges.csv`. The same table, one row per port, line and terminal, is `data/line_terminals.csv`: `SCHEDULE` is bold here, `LISTED` is plain. In this workspace SSA TEC I is `SSA` and APMT is `APM`.

**Bold** = seen on a vessel schedule published 28–30 Dec 2026.
Plain = the terminal lists the line, but no call was seen on a current schedule. Confirm before use.
— = nothing found.

| Shipping line | Manzanillo | Lázaro Cárdenas | Veracruz | Altamira |
|---|---|---|---|---|
| CMA CGM | **CONTECON**, SSA TEC I | **APMT**, LCT | ICAVE | **IPM** |
| COSCO | **CONTECON**, TIMSA, OCUPA | LCT | ICAVE | — |
| Evergreen | **CONTECON**, TIMSA, OCUPA | **LCT** | ICAVE | — |
| Hapag-Lloyd | **SSA TEC I**, CONTECON | APMT, LCT | ICAVE | **ATP** |
| HMM | **SSA TEC I**, **CONTECON** | APMT, LCT | — | — |
| Maersk (incl. Sealand, Hamburg Süd) | **SSA TEC I** | **APMT** | ICAVE | **ATP** |
| MSC | **CONTECON**, **SSA TEC I** | **LCT**, APMT | ICAVE | **IPM**, **ATP** |
| ONE | **SSA TEC I**, **CONTECON** | **APMT**, LCT | ICAVE | **IPM**, ATP |
| OOCL | **CONTECON**, TIMSA | LCT | ICAVE | **IPM** |
| PIL | **CONTECON**, TIMSA, OCUPA | **LCT** | — | — |
| Wan Hai | **CONTECON**, TIMSA, OCUPA, SSA TEC I | LCT | — | — |
| Yang Ming | **CONTECON**, TIMSA, OCUPA | LCT | — | — |
| ZIM | **SSA TEC I** | — | ICAVE | **ATP** |
| BAL | CONTECON | LCT | — | — |
| Seaboard | — | — | — | ATP |
| X-Press Feeders | — | — | — | ATP |
| Hugo Stinnes | — | — | — | ATP |
| SPARX | — | LCT | — | — |

## Rules for picking the terminal

1. The arrival notice or BL decides the terminal. This table only narrows the options.
2. If a cell has more than one terminal, do not guess. Ask for the terminal, or quote each one.
3. In Manzanillo the vessel name alone is not enough. Some ships are scheduled at both SSA TEC I and CONTECON within days (ONE SPIRIT, MSC CANDIDA, MSC VIVIENNE and ONE SIMPLICITY in Jan 2027).
4. The line on the BL may differ from the ship's operator, because lines share space on each other's ships. Use the terminal where the ship discharges.
5. LCL cargo may be moved from the discharge terminal to another warehouse. Confirm with the consolidator.

## Terminal names in the rates CSV

| Here | `terminal` value in the CSV |
|---|---|
| SSA TEC I | SSA Terminal Especializada de Contenedores I (TEC I) |
| OCUPA | SSA Terminal Multipropósito TM (OCUPA - Operadora de la Cuenca del Pacífico) |
| CONTECON | CONTECON Manzanillo (TEC II) |
| TIMSA | Hutchison Ports TIMSA (Terminal Internacional de Manzanillo) |
| APMT | APM Terminals Lázaro Cárdenas (TEC II) |
| LCT | Hutchison Ports LCT (Lázaro Cárdenas Terminal Portuaria de Contenedores) |
| ICAVE | Hutchison Ports ICAVE (Internacional de Contenedores Asociados de Veracruz) |
| ATP | ATP - Altamira Terminal Portuaria (Terminal de Usos Múltiples Núm. 1) |
| IPM | IPM - Infraestructura Portuaria Mexicana (Terminal de Usos Múltiples Núm. 1) |
| IPM (packages) | IPM - Infraestructura Portuaria Mexicana |

## Sources

| Terminal | Source | Date |
|---|---|---|
| CONTECON | Vessel schedule: https://www.contecon.mx/trafico-de-naves/ and line list: https://en.contecon.mx/ | 29 Dec 2026 |
| SSA TEC I | Vessel closings: https://www.ssamarine.mx/cierreBuques.aspx?id=1 (no line column, so the line was read from the ship's name) and line list: https://www.ssamarine.mx/manzanillo.html | 30 Dec 2026 |
| OCUPA | SSA service catalogue: https://www.ssamarine.mx/assets/pdf/herramientas-digitales/Cat%C3%A1logo%20Servicios%20Navieros%20Manzanillo.pdf | June 2024 (old) |
| TIMSA | Guía Rápida TIMSA 2026-2027, page 5 (96851PTUswxoK1EagjxoGNW7HcW9mUUlG7ifp4lQ.pdf) | 2026 |
| APMT, LCT | Port berthing plan 005925: https://puertolazarocardenas.com.mx/plc25/programacion-buques | 28 Dec 2026 |
| APMT, LCT | Line lists: https://www.apmterminals.com/es/lazaro-cardenas and https://hutchisonportslct.com/es/services | undated |
| LCT (BAL only) | https://mexicoxport.com/testabe/hutchison-ports-lct-atiende-primer-arribo-de-bal-container-line-en-lazaro-cardenas/ | undated |
| ICAVE | https://hutchisonportsicave.com/es/services | undated |
| ATP, IPM | Port schedule: https://puertoaltamira.com.mx/upl/sec//PROGRAMACION.pdf | 29 Dec 2026 |
| ATP | Closings: https://www.atpaltamira.com.mx/ETAS/cierres.pdf, services: https://avisos.atpaltamira.com.mx/publico/rutas, line list: https://www.atpaltamira.com.mx/en/ | Dec 2026 |

Lines change terminals when services change. Recheck the schedules monthly.
