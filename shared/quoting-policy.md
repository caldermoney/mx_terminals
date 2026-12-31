# Quoting policy: how these costs go to the client

1. **Pass-through at cost.** Terminal and line charges are meant to carry no markup. The quote is an estimate, settled at the real invoice with the receipt attached.
2. **Storage and demurrage are for the client's account.** Say so in the quote.
3. **For a delayed shipment**, include storage up to the planned dispatch date, and demurrage up to the delivery date plus 1 day to return the empty.
4. **Handling, empty return and storage are three lines.** "Maniobras de Terminal" holds release charges, plus the administration fee whenever the quote has storage days. "Retorno de Vacio" holds the empty return, priced by shipping line, when it applies. "Almacenaje en terminal" holds only the daily storage. Inspections go in "Previo en Destino".
5. **Name every charge** with an active item from [charge-items.md](charge-items.md). "Servicios Complementarios" is retired. If nothing fits, use "Servicio miscelaneo (describir)" and describe it.
6. **IVA to the client:** 16% on every MXN item, on Cargos collect, on Gestion logistica and on insurance. For the other USD items, use the IVA column in [charge-items.md](charge-items.md). The `iva_pct` columns in `../line-costs/data/` show what the line charges us, which can be different.

## Decided on 31 December 2026

1. **Storage per day:** the terminal's real rate for each day, not the flat 2,800.
2. **Line charges:** each line's real charges, not the flat USD 105 + 110. If a line has none on file, say they are missing.
3. **Demurrage with no rate on file:** ask the line. Leave it out of the total and show the highest rate on file as a reference.
4. **A delay caused by our own planning:** decided case by case. Someone must approve it before the client is billed.

## The usual estimates run low

The habitual flat figures for Maniobras and for storage come out under the real cost in most reconciliations. The figures, and what the rates give instead, are in [charge-items.md](charge-items.md) under "Estimate against real cost". Calculate from the rates. If asked for a flat figure, show both.
