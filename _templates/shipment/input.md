# Shipment input: fill the values after each colon, leave blank what you do not know

Dates are YYYY-MM-DD. Do not write client names here. Text after ` #` is ignored.

## Always

- load: FCL                  # FCL or LCL
- terminal:                  # SSA, OCUPA, CONTECON, TIMSA, ATP, IPM, ICAVE, LCT, APM (LCL rates: only SSA and OCUPA)
- arrival_date:              # cargo arrives at the port
- floor_date:                # container touched the ground. Blank = arrival_date
- gate_out_date:             # full container, or loose cargo, leaves the port

## FCL only

- container_type:            # 20DC 40DC 40HC 45HC 20RF 40RF 20OT 40OT 20FR 40FR; NOR = reefer used as dry, e.g. 40NOR
- containers: 1
- line:                      # Maersk, MSC, CMA CGM, Hapag-Lloyd, ONE, COSCO, Evergreen...
- bls: 1
- free_days:                 # demurrage free days from the shipping line, in the booking: often 21 from Asia and 14 from Europe, but check. Not the 7 storage free days, which the law fixes. Blank = the line's published standard, if any
- move: CY_PORT              # CY_PORT, CY_RAIL, DOOR_TRUCK or DOOR_RAIL. Decides demurrage and whether the empty return applies
- delivery_date:             # used only if empty_return_date is blank: return = delivery + 1 day
- empty_return_date:         # the line receives the empty
- empty_yard:                # only if the return instruction names it, as in empty_return_by_yard.csv. NONE = the line approved that it is not returned
- client_returns_empty: no   # yes = no empty return charge
- shipper_owned: no          # yes = no demurrage and no empty return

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
