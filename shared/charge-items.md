# Charge items: the names, units and usual amounts we quote and invoice

Use this to turn calculated costs into quote lines. It covers sea imports. Item names come from the active charge catalog; its export date is in [sources.md](sources.md). Usual amounts come from 37 sea quotes (2 November to 28 December 2026), 52 sea invoices (30 October to 29 December) and 11 final cost reconciliations. No client data is included.

These are selling amounts and habits, not costs. For the real cost, use `../terminal-costs/` and `../line-costs/`.

## Parts of a quote, in order

1. **Transporte Internacional**, in USD. If the client bought the freight (CFR, CIF), this part is called **Liberacion Documental** and has only release charges.
2. **Gestion de terminal y entrega**, in MXN. Delivery is sometimes its own part, **Entrega**.
3. **Honorario de agente aduanal**, in MXN. An estimate for reference: the client normally pays the broker directly.

## FCL items

"At cost" means the catalog default is to copy the cost. "Our price" means we set it.

| Item | Unit | Type | Usual amount | IVA in quotes |
|---|---|---|---|---|
| **USD part** | | | | |
| Previo / inspeccion en origen | Container | Our price | 530 for one container; 330 each for two or more | 0% |
| Flete maritimo FCL | Container | Our price | Ask. See "Freight" | 0% |
| Cargos de origen agente | Container | At cost | 175 | 0% |
| Cargos de naviera (contenedor) | Container | At cost | **Calculate it** by line. Old habit: 105 | 0% |
| Cargos collect | Shipment | At cost | **Calculate it** by line. Old habit: 110 | 16% |
| Gestion logistica | Container in quotes, Shipment in the catalog | Our fee | 450; often 400 for two or more containers | 16% |
| Seguro de Carga | Shipment | Our price | 0.5% of the invoice value, minimum 90 | 16% |
| **MXN part** | | | | |
| Maniobras de Terminal | Container | At cost | **Calculate it**: release charges, plus the administration fee if the quote has storage days. Old habit: 14,500 | 16% |
| Retorno de Vacio | Container | At cost | **By shipping line**: 5,000 to 5,750 at Manzanillo, 5,500 if the line is not known | 16% |
| Almacenaje en terminal | Container-day | At cost | **The terminal's real rate** for each day. Old habit: 2,800 x containers x days. 3 days; 4 or 5 in some mid-December quotes | 16% |
| Previo en Destino | Container | Our price | 10,500 to 12,500, only if expected | 16% |
| Gestion aduanal | Declaration | Our fee | 10,000; often 8,000 for two or more containers | 16% |
| Entrega a destino | Shipment | Our price | See "Delivery" | 16% |
| Honorarios de Agente Aduanal | Declaration | Reference | 8,000; sometimes 7,000 | 16% |

Two fees are ours, and they are different items:

- **Gestion logistica** is the fee in the USD part. Six December quotes used "Gestion aduanal" there by mistake. Do not copy them.
- **Gestion aduanal** is the fee in the MXN part.

**Cargos collect always carries 16% IVA** to the client, whatever IVA the line charged us. Older quotes at 0% are wrong.

## LCL items

| Item | Unit | Usual amount |
|---|---|---|
| Flete maritimo LCL | CBM in the catalog, but quoted as one total | USD 440 to 680 for 2 to 5 m3; 1,100 to 1,350 for 10 to 11 m3 |
| Cargos collect | Shipment | USD 20 to 100 |
| Desconsolidacion LCL | Shipment | USD 25 to 120 |
| Seguro de Carga | Shipment | Same rule as FCL |
| Maniobras de Terminal | Shipment | MXN 6,500 for small cargo; 12,500 for 10 to 11 m3 |
| Previo en Destino | Shipment | MXN 6,500 to 8,500 |
| Almacenaje en terminal | Day | MXN 250 per m3 per day, **minimum 9 m3** (2,250 a day), 6 days |
| Gestion aduanal | Declaration | MXN 6,000 to 8,000 |
| Transporte Intraportuario | Shipment | MXN 4,000 to 4,500 quoted; 4,500 to 6,000 invoiced |

The 9 m3 minimum for storage appears in quotes from 18 December. Most earlier quotes used the real volume and came out too low. Always apply the minimum.

## Items used only when needed

| Item | Unit | Type | Seen |
|---|---|---|---|
| Demoras de Contenedor (Naviera) con IVA | Container | At cost | USD rate x days x exchange rate, plus 16% IVA |
| Demoras de contenedor (naviera) | Container | At cost | Not used in this period |
| Estadias de Unidad | Day | At cost | MXN 12,750 a day |
| Tramite de Avisos Automaticos | Document | At cost | MXN 4,000 and 6,500 |
| Servicios complementarios del agente aduanal | Declaration | Our price | MXN 20 to 5,020 |
| Servicio miscelaneo (describir) | Shipment | Our price | NOM labelling or UVA: MXN 2,000 to 3,750 per document. Always describe it |
| Recoleccion en origen; Gastos de exportacion en origen | Shipment | Our price | USD 550 each |

Also active, with little or no use seen: Cargos de terminal en origen / transito (extranjero), Arrastre de contenedor, Flete en falso, Liberacion documental, Maniobras de contenedor / carga, Flete maritimo carga proyecto, Tramite VUCEM, Tramite ISF, Pago de Derechos, Almacenaje en el extranjero, Transporte in-bond, Apertura y cierre de in-bond, Cruce fronterizo (transfer), Despacho aduanal USA.

## Which item each cost goes to

| Calculated cost | Item |
|---|---|
| Release charges, administration fee, cleaning | Maniobras de Terminal |
| Empty return | Retorno de Vacio |
| Daily storage, with its long stay surcharge | Almacenaje en terminal |
| DESYCON, previo ocular, extra labour for an inspection | Previo en Destino |
| Line charges per container | Cargos de naviera (contenedor) |
| Line charges per BL | Cargos collect |
| Demurrage | Demoras de Contenedor (Naviera) con IVA |

## Two rules set on 30 December 2026

1. **Retorno de Vacio is its own line** in every FCL quote where it applies, one per container. Take the price from `../terminal-costs/data/empty_return_by_line.csv`, and the higher figure if there is a range. Leave it out only in the cases listed under Empty return in `../terminal-costs/rules.md`, such as when the client returns the container or the line delivers to the door.
2. **Add the administration fee to Maniobras de Terminal whenever the quote has storage days.** One per container, from the `ADMIN_FEE` row in `../terminal-costs/data/standard_charges.csv`. Comment for the line: "Incluye cargo de administracion de la terminal, aplicable solo si se genera almacenaje".

Example, one 40 ft at SSA with Hapag-Lloyd and 3 storage days, MXN before IVA:

| Item | Calculation | Amount |
|---|---|---|
| Maniobras de Terminal | 10,065.44 + 4,869.92 | 14,935.36 |
| Retorno de Vacio | 1 x 5,000 | 5,000.00 |
| Almacenaje en terminal | 3 x 3,127.75 | 9,383.25 |
| **Total** | | **29,318.61** |

Quotes and invoices before this date put the empty return inside Maniobras de Terminal and left out the administration fee. Do not copy them. The final reconciliation must also show Retorno de Vacio on its own line, or the comparison will not match.

## Old names

These are deactivated. Use the new name.

| Old | New |
|---|---|
| Transporte Maritimo | Flete maritimo FCL or LCL |
| Cargos Origen - Contenedor | Cargos de origen agente |
| Cargos Naviera - Contenedor | Cargos de naviera (contenedor) |
| Cargos Naviera - B/L; Cargos Collect - LCL | Cargos collect |
| Previo en Origen | Previo / inspeccion en origen |
| Cargo por Gestion Logistica | Gestion logistica |
| Cargo por Gestion Aduanal | Gestion aduanal |
| Almacenajes en Terminal | Almacenaje en terminal |
| Transporte a Destino | Entrega a destino |
| Desconsolidacion de Carga LCL | Desconsolidacion LCL |
| 1 - Demoras de Contenedor (+ IVA) | Demoras de Contenedor (Naviera) con IVA |
| Servicios Complementarios | Servicios complementarios del agente aduanal, or Servicio miscelaneo (describir) |

## Delivery (Entrega a destino), MXN before IVA

| Route | One container | Two containers on one truck (Full) |
|---|---|---|
| Manzanillo to Monterrey area | 71,500 to 73,500; overweight 78,500 to 80,500 | |
| Manzanillo to Mexico City and State of Mexico | 59,500 to 69,000 | 91,500 to 95,000 |
| Manzanillo to Altamira | | 93,000 |
| Manzanillo to Guadalajara area | 70,000 | |
| Manzanillo to San Luis Potosi | 73,500 | |
| Manzanillo to Culiacan | 77,500 | |
| Altamira to Monterrey area | 39,750; overweight 40,350 | |

LCL delivery ran from 5,500 inside Manzanillo to 21,500, with one of 63,500 on a dedicated truck. Trucking changes: use this as a sanity check, not as a rate.

## Freight

China to Manzanillo was quoted at USD 5,400 to 5,700 per container in early November and 4,300 to 4,800 in the second half of December. Never reuse an old freight rate: ask for the current one.

## How invoicing goes

1. **Freight invoice:** the USD part, in USD or MXN.
2. **"Despacho Aduanal" invoice:** the MXN part, at the quoted estimates, paid before release.
3. **Separate invoices** for extras as they appear: more storage, demurrage, truck detention, notices.
4. **At closing**, a reconciliation compares each item with the real cost. The difference goes in a complementary invoice or a credit note.

Some repeat clients are invoiced at real cost instead of the estimate.

## Estimate against real cost

| Item | Quoted | Real, in 8 FCL reconciliations |
|---|---|---|
| Maniobras de Terminal with the empty return, per container | 14,500 (one at 18,500) | 14,869 to 28,069, median 18,906. Above the estimate in 7 of 8 |
| Almacenaje en terminal | Usually 3 days | None in 2 of 8. The worst was 30,306 against 7,500 |

In 2 of 3 LCL reconciliations, Maniobras also ended above the estimate: 15,503 against 7,500, and 22,480 against 14,500.

What the rates give today, 40 ft at Manzanillo: about 15,000 to 15,800 per container with no storage and no inspection, now as two lines of about 10,000 for Maniobras and 5,000 to 5,750 for Retorno de Vacio; and 2,828 to 3,128 a day for paid days 1 to 3, plus the administration fee once, against the habitual 2,800.

The flat line charges, USD 105 per container plus 110, do not cover every line. They fall short with Maersk and T.S. Lines, and with CMA CGM from two containers. Quote the line's real charges from `../line-costs/`, as decided in [quoting-policy.md](quoting-policy.md).
