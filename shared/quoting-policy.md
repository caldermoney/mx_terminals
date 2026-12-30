# Quoting policy: how these costs go to the client

1. **Pass-through at cost.** Terminal and line charges are meant to carry no markup. The quote is an estimate, settled at the real invoice with the receipt attached.
2. **Storage and demurrage are for the client's account.** Say so in the quote.
3. **For a delayed shipment**, include storage up to the planned dispatch date, and demurrage up to the delivery date plus 1 day to return the empty.
4. **Handling, empty return and storage are three lines.** "Maniobras de Terminal" holds release charges, plus the administration fee whenever the quote has storage days. "Retorno de Vacio" holds the empty return, priced by shipping line. "Almacenaje en terminal" holds only the daily storage. Inspections go in "Previo en Destino".
5. **Name every charge** with an active item from [charge-items.md](charge-items.md). "Servicios Complementarios" is retired. If nothing fits, use "Servicio miscelaneo (describir)" and describe it.
6. **IVA to the client:** 16% on every MXN item, on Cargos collect, on Gestion logistica and on insurance. For the other USD items, use the IVA column in [charge-items.md](charge-items.md). The `iva_pct` columns in `../line-costs/data/` show what the line charges us, which can be different.

## The usual estimates run low

| Line in the quote | Usual estimate, MXN | What the rates give |
|---|---|---|
| Maniobras per container, with the empty return inside | 14,500 | About 15,000 to 15,800 at Manzanillo with no storage and no inspection. Now two lines: about 10,000 for Maniobras and 5,000 to 5,750 for Retorno de Vacio |
| Storage per day, 40 ft | 2,800 | 2,828 to 3,128 for paid days 1 to 3, plus the administration fee once |

Calculate from the rates instead of using the flat estimates. If asked for a flat figure, show both.
