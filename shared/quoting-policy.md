# Quoting policy: how these costs go to the client

1. **Pass-through at cost.** Terminal and line charges are meant to carry no markup. The quote is an estimate, settled at the real invoice with the receipt attached.
2. **Storage and demurrage are for the client's account.** Say so in the quote.
3. **For a delayed shipment**, include storage up to the planned dispatch date, and demurrage up to the delivery date plus 1 day to return the empty.
4. **Handling, empty return and storage are three lines.** "Maniobras de Terminal" holds release charges, plus the administration fee whenever the quote has storage days. "Retorno de Vacio" holds the empty return, priced by shipping line. "Almacenaje en terminal" holds only the daily storage. Inspections go in "Previo en Destino".
5. **Name every charge** with an active item from [charge-items.md](charge-items.md). "Servicios Complementarios" is retired. If nothing fits, use "Servicio miscelaneo (describir)" and describe it.
6. **IVA to the client:** 16% on every MXN item, on Cargos collect, on Gestion logistica and on insurance. For the other USD items, use the IVA column in [charge-items.md](charge-items.md). The `iva_pct` columns in `../line-costs/data/` show what the line charges us, which can be different.

## The usual estimates run low

The habitual flat figures for Maniobras and for storage come out under the real cost in most reconciliations. The figures, and what the rates give instead, are in [charge-items.md](charge-items.md) under "Estimate against real cost". Calculate from the rates. If asked for a flat figure, show both.
