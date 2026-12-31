# Shipping line → terminal (Mexico)

Container services only. Terminals carry the codes of `rules.md`, Terminals. The same table, one row per port, line and terminal, is `data/line_terminals.csv`: `SCHEDULE` is bold here, `LISTED` is plain; both are defined in `../shared/rate-status.md`. The date each source was read is in the Sources table below.

**Bold** = `SCHEDULE`. Plain = `LISTED`: confirm before use. — = nothing found.

| Shipping line | Manzanillo | Lázaro Cárdenas | Veracruz | Altamira |
|---|---|---|---|---|
| CMA CGM | **CONTECON**, SSA | **APM**, LCT | ICAVE | **IPM** |
| COSCO | **CONTECON**, TIMSA, OCUPA | LCT | ICAVE | — |
| Evergreen | **CONTECON**, TIMSA, OCUPA | **LCT** | ICAVE | — |
| Hapag-Lloyd | **SSA**, CONTECON | APM, LCT | ICAVE | **ATP** |
| HMM | **SSA**, **CONTECON** | APM, LCT | — | — |
| Maersk (incl. Sealand, Hamburg Süd) | **SSA** | **APM** | ICAVE | **ATP** |
| MSC | **CONTECON**, **SSA** | **LCT**, APM | ICAVE | **IPM**, **ATP** |
| ONE | **SSA**, **CONTECON** | **APM**, LCT | ICAVE | **IPM**, ATP |
| OOCL | **CONTECON**, TIMSA | LCT | ICAVE | **IPM** |
| PIL | **CONTECON**, TIMSA, OCUPA | **LCT** | — | — |
| Wan Hai | **CONTECON**, TIMSA, OCUPA, SSA | LCT | — | — |
| Yang Ming | **CONTECON**, TIMSA, OCUPA | LCT | — | — |
| ZIM | **SSA** | — | ICAVE | **ATP** |
| BAL | CONTECON | LCT | — | — |
| Seaboard | — | — | — | ATP |
| X-Press Feeders | — | — | — | ATP |
| Hugo Stinnes | — | — | — | ATP |
| SPARX | — | LCT | — | — |

## Rules for picking the terminal

1. The arrival notice or BL decides the terminal. This table only narrows the options.
2. If a cell has more than one terminal, do not guess. Ask for the terminal, or quote each one.
3. In Manzanillo the vessel name alone is not enough. Some ships are scheduled at both SSA and CONTECON within days (ONE SPIRIT, MSC CANDIDA, MSC VIVIENNE and ONE SIMPLICITY in Jan 2027).
4. The line on the BL may differ from the ship's operator, because lines share space on each other's ships. Use the terminal where the ship discharges.
5. LCL cargo may be moved from the discharge terminal to another warehouse. Confirm with the consolidator.

## Sources

| Terminal | Source | Date |
|---|---|---|
| CONTECON | Vessel schedule: https://www.contecon.mx/trafico-de-naves/ and line list: https://en.contecon.mx/ | 29 Dec 2026 |
| SSA | Vessel closings: https://www.ssamarine.mx/cierreBuques.aspx?id=1 (no line column, so the line was read from the ship's name) and line list: https://www.ssamarine.mx/manzanillo.html | 30 Dec 2026 |
| OCUPA | SSA service catalogue: https://www.ssamarine.mx/assets/pdf/herramientas-digitales/Cat%C3%A1logo%20Servicios%20Navieros%20Manzanillo.pdf | June 2024 (old) |
| TIMSA | Guía Rápida TIMSA 2026-2027, page 5 (96851PTUswxoK1EagjxoGNW7HcW9mUUlG7ifp4lQ.pdf) | 2026 |
| APM, LCT | Port berthing plan 005925: https://puertolazarocardenas.com.mx/plc25/programacion-buques | 28 Dec 2026 |
| APM, LCT | Line lists: https://www.apmterminals.com/es/lazaro-cardenas and https://hutchisonportslct.com/es/services | undated |
| LCT (BAL only) | https://mexicoxport.com/testabe/hutchison-ports-lct-atiende-primer-arribo-de-bal-container-line-en-lazaro-cardenas/ | undated |
| ICAVE | https://hutchisonportsicave.com/es/services | undated |
| ATP, IPM | Port schedule: https://puertoaltamira.com.mx/upl/sec//PROGRAMACION.pdf | 29 Dec 2026 |
| ATP | Closings: https://www.atpaltamira.com.mx/ETAS/cierres.pdf, services: https://avisos.atpaltamira.com.mx/publico/rutas, line list: https://www.atpaltamira.com.mx/en/ | Dec 2026 |

Lines change terminals when services change. Recheck the schedules monthly.
