# Shipment input: fill the values after each colon, leave blank what you do not know

Dates are YYYY-MM-DD. Do not write client names here. Text after ` #` is ignored.

## Always

- load: FCL
- terminal: SSA
- arrival_date: 2026-12-01
- floor_date: 2026-12-01
- gate_out_date: 2026-12-15

## FCL only

- container_type: 40HC
- containers: 1
- line: Maersk
- bls: 1
- free_days: 7
- move: CY_PORT              # CY_PORT, CY_RAIL, DOOR_TRUCK or DOOR_RAIL
- delivery_date:             # used only if empty_return_date is blank: return = delivery + 1 day
- empty_return_date: 2026-12-18
- empty_yard:                # only if the return instruction names it, as in empty_return_by_yard.csv
- client_returns_empty: no
- shipper_owned: no          # yes = no demurrage

## LCL only

- deconsolidation_date:      # day 1 of LCL storage
- pieces:                    # 2 x 120x100x150 + 1 x 80x60x50   (length x width x height, cm)
- volume_m3:                 # instead of pieces

## Weight: LCL always; FCL at ATP, IPM and ICAVE, or for an inspection charged by tonne

- weight_kg:                 # total of all the cargo

## Only if it applies

- dangerous: no
- imo_class:
- over_height: no
- over_width_sides: 0        # 0, 1 or 2
- floor_time:                # HH:MM, OCUPA only
- gate_out_time:             # HH:MM, OCUPA only
- extras:                    # inspection, cleaning, etc. Exact names from extras.csv (LCL: lcl_charges.csv), joined with +, units with *: DESYCON + Extra labour, first shift * 2
- usd_mxn:                   # exchange rate, only to add one combined total
