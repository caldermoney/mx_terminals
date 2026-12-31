// Spanish for what calculate.py writes in English: charge names, units, notes and errors. The page calls MX_ES.
// A message with no entry here is shown in English. After changing a message in calculate.py, change it here too.
window.MX_ES = (function () {
  const NAMES = {
    // extras.csv and lcl_charges.csv
    "DESYCON requested by the broker, with moves": "DESYCON solicitado por el agente, con movimientos", "DESYCON ordered by another authority": "DESYCON ordenado por otra autoridad",
    "Previo (visual) with moves": "Previo ocular con movimientos", "Previo in special area": "Previo en área especial", "Fumigation inspection": "Previo para fumigación",
    "Extra labour, first shift": "Personal adicional, primer turno", "Electronic data validation": "Validación electrónica de datos",
    "Reefer connection": "Conexión de refrigerado", "Reefer connection, 20 ft": "Conexión de refrigerado, 20 pies", "Reefer connection, 40 ft": "Conexión de refrigerado, 40 pies", "Reefer connection, 45 ft": "Conexión de refrigerado, 45 pies",
    "Simple cleaning, dry": "Limpieza simple, seco", "Special cleaning, dry": "Limpieza especial, seco", "Cleaning, 40 ft reefer": "Limpieza, refrigerado de 40 pies",
    "Terminal move for inspection": "Movimiento en terminal para inspección", "Previo ocular (visual)": "Previo ocular", "Sunday surcharge on vessel-to-yard": "Recargo dominical, muelle a patio",
    "Holiday surcharge on delivery": "Recargo por día festivo en la entrega", "Appointment changed, cancelled or missed": "Cita cambiada, cancelada o perdida", "Outside contractor entry": "Ingreso de proveedor externo",
    "Wrapping and material": "Emplaye y material", "DESYCON, difficult cargo": "DESYCON, carga difícil", "DESYCON, refrigerated or frozen": "DESYCON, refrigerado o congelado",
    "DESYCON at the border inspection point (PIF)": "DESYCON en el punto de inspección fronteriza (PIF)", "Express release": "Despacho exprés", "Data change": "Cambio de datos",
    "Package A: DESYCON, all moves included": "Paquete A: DESYCON, con todos los movimientos", "Package B: visual, all moves included": "Paquete B: previo ocular, con todos los movimientos",
    "Package C: express visual on the truck, all moves included": "Paquete C: previo ocular exprés sobre camión, con todos los movimientos", "Stacking surcharge": "Recargo por estiba", "Missed or cancelled appointment": "Cita perdida o cancelada",
    "DESYCON: unload line": "DESYCON: desconsolidación", "DESYCON: reload line": "DESYCON: consolidación", "Express visual package": "Paquete de previo ocular exprés", "Partial physical review in module": "Revisión física parcial en módulo",
    "Yard labour": "Mano de obra en patio", "Reefer power": "Energía para refrigerado", "DESYCON, unload and reload": "DESYCON, vaciado y llenado", "Yard labour, daytime": "Mano de obra en patio, turno de día",
    "Dangerous goods charge": "Cargo por carga peligrosa", "Move to inspection area and back": "Movimiento al área de inspección y regreso",
    "Morelia package: vessel-to-yard, visual inspection and truck delivery": "Paquete Morelia: muelle a patio, previo ocular y entrega a camión", "Express delivery, same day": "Entrega exprés, mismo día",
    "Package C-DESYCON with truck delivery": "Paquete C: DESYCON con entrega a camión", "Package A: visual on the truck, with delivery": "Paquete A: previo ocular sobre camión, con entrega", "Extra gate clerk (portalonero)": "Portalonero adicional",
    "Covered special area": "Área especial techada", "Lashing material": "Material de sujeción", "Forklift rental": "Renta de montacargas", "CIMA wash, normal": "Lavado CIMA, normal", "CIMA wash, special": "Lavado CIMA, especial",
    "PTD wash, normal": "Lavado PTD, normal", "Impala wash, from": "Lavado Impala, desde", "ALMAN special wash": "Lavado especial ALMAN", "Container Care ICAVE special wash": "Lavado especial Container Care ICAVE",
    "Administration and control": "Administración y control", "Documentation": "Control documental", "Delivery, warehouse to truck": "Entrega, almacén a camión", "Delivery": "Entrega", "Inspection": "Inspección", "Visual inspection": "Previo ocular", "Appointment rescheduling": "Reprogramación de cita",
    // local_charges.csv
    "Documentation, destination": "Documentación en destino", "Terminal handling, destination": "Manejo en terminal, destino", "Container Protect Essential": "Protección de contenedor (Container Protect Essential)", "Equipment Handling Import": "Manejo de equipo, importación",
    "Release fee": "Liberación", "Basic cleaning": "Limpieza básica", "Merchant haulage admin fee": "Administración de transporte por cuenta del cliente", "Container protection fee": "Protección de contenedor", "Manifest corrector": "Corrector de manifiesto", "Invoice reissue": "Refacturación",
    "Container inspection and survey": "Inspección y revisión de contenedor", "Serenity premium container guarantee": "Garantía de contenedor Serenity premium", "Local terminal recovery": "Recuperación local de terminal", "Empty handling, Veracruz only": "Manejo de vacío, solo Veracruz", "Empty handling, Altamira only": "Manejo de vacío, solo Altamira",
    "Invoice amendment": "Corrección de factura", "Late payment": "Pago tardío", "Cargo release fee": "Liberación de carga", "Inspection fee, destination": "Inspección en destino", "Equipment transfer, destination": "Traslado de equipo en destino", "Container Premium": "Contenedor premium", "Carrier security": "Seguridad de la naviera", "Release amendment": "Corrección de liberación",
    "Container service charge": "Servicio de contenedor", "Per-BL charge": "Cargo por BL", "Per-container charge": "Cargo por contenedor", "Cleaning fee": "Limpieza", "Cleaning": "Limpieza", "Release (revalidacion)": "Revalidación", "Release": "Liberación", "Container handling": "Manejo de contenedor", "Container cleaning": "Limpieza de contenedor",
    "Port security (ISD), collected on the BL": "Seguridad portuaria (ISD), cobrada en el BL", "Local charge": "Cargo local", "Local charges": "Cargos locales", "Charges collected on the BL": "Cargos cobrados en el BL", "Late release, from business day 8": "Liberación tardía, desde el día hábil 8", "Late release, from business day 15": "Liberación tardía, desde el día hábil 15",
    "Delivery order": "Orden de entrega", "Service": "Servicio", "Handling": "Manejo", "Container insurance": "Seguro de contenedor", "Import container management": "Gestión de contenedor de importación", "Container damage cover": "Cobertura por daños al contenedor", "ISPS, collected on the BL": "ISPS, cobrado en el BL", "Container protection": "Protección de contenedor", "Container protection, 40 ft reefer": "Protección de contenedor, refrigerado de 40 pies",
    // yards and guarantees
    "OCUPA inside the terminal": "OCUPA, dentro de la terminal", "no pattern": "sin patrón", "unknown": "sin dato", "SSA; sometimes CIMA": "SSA; a veces CIMA", "CIMA; lately TIMSA or PTD": "CIMA; últimamente TIMSA o PTD", "Impala; sometimes PTD": "Impala; a veces PTD", "PTD; varies": "PTD; varía", "OCUPA; also ALMAN, EDUANG": "OCUPA; también ALMAN, EDUANG", "Altaport or Altamira Multimodal": "Altaport o Altamira Multimodal",
    "ASK": "pregunta el monto", "Required; amount ASK": "obligatoria; pregunta el monto", "USD 1000 per container": "USD 1,000 por contenedor", "MXN 20000 per container": "MXN 20,000 por contenedor", "USD 1000 dry; 2500 special or reefer": "USD 1,000 seco; 2,500 especial o refrigerado", "USD 1000 dry; 1500 reefer": "USD 1,000 seco; 1,500 refrigerado",
    "MXN 22000 dry; 66000 reefer, dangerous or special": "MXN 22,000 seco; 66,000 refrigerado, peligroso o especial", "MXN 20000 dry; 30000 special or reefer": "MXN 20,000 seco; 30,000 especial o refrigerado",
  };
  const WORDS = {
    "container": "contenedor", "container-day": "contenedor-día", "tonne": "tonelada", "t or m3": "t o m³", "t or m3 x day": "t o m³ por día", "event": "evento", "bl": "BL", "shipment": "embarque", "person-shift": "persona-turno", "man-hour": "hora-hombre", "ton": "tonelada",
    "DRY": "seco", "REEFER": "refrigerado", "REEFER_USED_AS_DRY": "refrigerado usado como seco", "OPEN_TOP": "open top", "FLAT_RACK": "flat rack", "ISOTANK": "isotanque", "DANGEROUS": "carga peligrosa", "SPECIAL": "especial", "NOT_REEFER": "no refrigerado", "ANY": "cualquiera",
    "dangerous goods": "carga peligrosa", "oversized": "sobredimensión", "oversized cargo": "carga sobredimensionada", "special cargo": "carga especial", "reefer": "refrigerado", "refrigerated containers": "contenedores refrigerados", "open top flat rack isotank": "open top, flat rack o isotanque",
    "WHARFAGE": "muellaje", "RELEASE_PACKAGE": "paquete de liberación", "VESSEL_TO_YARD": "muelle a patio", "YARD_TO_TRUCK": "patio a camión", "TRUCK_TO_YARD": "camión a patio", "TERMINAL_HAULAGE": "acarreo en terminal", "DOCUMENTATION": "control documental", "PORT_SECURITY": "seguridad portuaria", "YARD_STACKING": "estiba", "TRUCK_SCHEDULING": "programación de camión", "ADMIN_FEE": "administración y control",
    "BILLED": "facturada", "TARIFF": "en tarifa", "CHECK": "por verificar", "PUBLISHED": "publicada", "NOTICE": "según aviso de la naviera", "LINE_NOTICE": "según aviso de la naviera", "OLD_LIST": "de una lista vieja", "INFERRED": "inferida", "MEDIUM certainty": "con certeza media", "LOW certainty": "con certeza baja",
  };
  const FIELDS = {
    load: "Tipo de carga", terminal: "Terminal", arrival_date: "Llegada al puerto", floor_date: "Fecha de piso", gate_out_date: "Fecha de salida", container_type: "Tipo de contenedor", containers: "Contenedores", line: "Naviera", bls: "Bills of lading", free_days: "Días libres de demoras",
    move: "Entrega", delivery_date: "Fecha de entrega", empty_return_date: "Devolución del vacío", empty_yard: "Patio de devolución", deconsolidation_date: "Fecha de desconsolidación", pieces: "Bultos", volume_m3: "Volumen", weight_kg: "Peso", imo_class: "Clase IMO", over_width_sides: "Lados con sobreancho",
    dangerous: "Carga peligrosa", over_height: "Sobrealtura", client_returns_empty: "El cliente devuelve el vacío", shipper_owned: "Contenedor del embarcador", usd_mxn: "Tipo de cambio", floor_time: "Hora de piso", gate_out_time: "Hora de salida",
  };
  const w = (s) => WORDS[s] ?? s, f = (s) => FIELDS[s] ?? s;
  const late = (n) => `${n} ${n === "1" ? "día" : "días"} de atraso`;
  const days = (s) => s.replace("-on", " en adelante").replace("-", " a ");

  const ITEMS = [
    [/^(.+): (.+) \+(\d+)%$/, (m) => `${name(m[1])}: ${w(m[2])} +${m[3]}%`],
    [/^Long stay, day (\d+) on: \+(\d+)%$/, (m) => `Estadía larga, desde el día ${m[1]}: +${m[2]}%`],
    [/^Storage, paid days? (\d+) on$/, (m) => `Almacenaje, desde el día pagado ${m[1]}`],
    [/^Storage, paid days? (\S+)$/, (m) => `Almacenaje, días pagados ${days(m[1])}`],
    [/^Empty return, usual yard (.+)$/, (m) => `Retorno de vacío, patio usual ${name(m[1])}`],
    [/^Empty return, (.+)$/, (m) => `Retorno de vacío, ${name(m[1])}`],
    [/^Demurrage, day (\S+) rate$/, (m) => `Demoras, tarifa del día ${days(m[1])}`],
    [/^(.+), days (\d+-\S+)$/, (m) => `${name(m[1])}, días ${days(m[2])}`],
  ];
  // [pattern, Spanish, field of the form it is about]
  const MESSAGES = [
    // input errors: what happened and what to do
    [/^load must be/, () => "Elige contenedor completo o carga suelta.", "load"],
    [/^terminal must be/, () => "Falta la terminal. Elígela en la lista.", "terminal"],
    [/^(\w+) is empty$/, (m) => `Falta un dato: ${f(m[1])}.`, 1],
    [/^floor_date is before/, () => "La fecha de piso no puede ser anterior a la llegada.", "floor_date"],
    [/^gate_out_date is before/, () => "La fecha de salida tiene que ser igual o posterior al primer día de almacenaje.", "gate_out_date"],
    [/^the empty return is before/, () => "La devolución del vacío tiene que ser igual o posterior a la salida del puerto.", "empty_return_date"],
    [/^container_type not recognised: ''/, () => "Falta el tipo de contenedor. Por ejemplo, 40HC.", "container_type"],
    [/^container_type not recognised: '(.*?)'/, (m) => `No reconozco el tipo de contenedor ${m[1]}. Usa uno de la lista, por ejemplo 40HC.`, "container_type"],
    [/^containers and bls must/, () => "Pon al menos 1 contenedor y 1 BL.", "containers"],
    [/^line must be one of/, () => "Elige la naviera de la lista.", "line"],
    [/^move not recognised/, () => "Elige una forma de entrega de la lista.", "move"],
    [/^over_width_sides must/, () => "Los lados con sobreancho son 0, 1 o 2.", "over_width_sides"],
    [/^(\w+) must be yes or no/, (m) => `Responde sí o no en ${f(m[1])}.`, 1],
    [/^(\w+) is not a YYYY-MM-DD date/, (m) => `Revisa la fecha en ${f(m[1])}.`, 1],
    [/^(\w+) is not a whole number/, (m) => `Escribe un número entero en ${f(m[1])}, sin comas ni unidades.`, 1],
    [/^(\w+) is not a number/, (m) => `Escribe un número en ${f(m[1])}, sin comas ni unidades.`, 1],
    [/^(\w+) cannot be negative/, (m) => `${f(m[1])} no puede ser negativo.`, 1],
    [/^time must be HH:MM/, () => "Escribe la hora como 8:42.", "floor_time"],
    [/^pieces not understood: '(.*)'/, (m) => `No entiendo los bultos "${m[1]}". Escríbelos así: 2 x 120x100x150.`, "pieces"],
    [/^LCL needs weight_kg/, () => "La carga suelta necesita el peso y, además, los bultos o el volumen.", "weight_kg"],
    [/^(.+): the number of days must be whole$/, (m) => `${name(m[1])}: escribe días completos.`, "extra_units"],
    // dates
    [/^Dates: (\d+) rates? used here start on file after this shipment, the latest on (\S+): (.+?)(\.\.\.)?\. Price it with the rates of its own date$/,
      (m) => `${m[1] === "1" ? "1 tarifa empieza" : m[1] + " tarifas empiezan"} después de este embarque; la más reciente, el ${m[2]}. Usa las tarifas de esa fecha.`],
    [/^Dates: gate-out (\S+) is after the increase (\S+) usually makes around (\S+)\./, (m) => `La salida es el ${m[1]}, después del aumento que ${m[2]} suele hacer hacia el ${m[3]}. Estas tarifas son las anteriores; calcula entre 10% y 16% más.`],
    // missing
    [/^(\w+) (\w+): no rate for (\d+) ft$/, (m) => `${m[1]}, ${w(m[2])}: no hay tarifa para ${m[3]} pies`],
    [/^(\w+) (\w+): charged per tonne, weight_kg is empty$/, (m) => `${m[1]}, ${w(m[2])}: se cobra por tonelada y falta el peso`],
    [/^(\w+) reefer connection: no rate for (\d+) ft$/, (m) => `${m[1]}: no hay tarifa de conexión de refrigerado para ${m[2]} pies`],
    [/^Reefer connection: add it/, () => "Agrega la conexión de refrigerado en Inspecciones y extras, con el número de días, o confirma que no aplica"],
    [/^Empty return after rail/, () => "Retorno de vacío por tren: regresa a un patio interior y no hay precio registrado. Pregunta a la naviera cuál es y escríbelo en Patio de devolución"],
    [/^Empty return at '(.+)', (.+): yard not on file$/, (m) => `Retorno de vacío en ${name(m[1])}, ${m[2]}: ese patio no está registrado`],
    [/^Empty return at (.+): no rate on file/, (m) => `Retorno de vacío en ${m[1]}: no hay tarifa registrada. Pregunta el patio y su precio`],
    [/^Storage: (\d+) of (\d+) paid days have no rate at (\w+)(?: for (\d+) ft)?$/, (m) => `Almacenaje: ${m[1]} de ${m[2]} ${m[2] === "1" ? "día pagado" : "días pagados"} sin tarifa en ${m[3]}${m[4] ? ` para ${m[4]} pies` : ""}`],
    [/^(\w+): surcharge for (.+) is not on file$/, (m) => `${m[1]}: no hay recargo registrado para ${w(m[2])}`],
    [/^Extra '(.+)': not in \S+ for (\w+)/, (m) => `${name(m[1])}: no hay tarifa en ${m[2]}. Elige un cargo de esa terminal`],
    [/^(.+): write the number of days, e\.g\. \* 3$/, (m) => `${name(m[1])}: falta el número de días`],
    [/^(.+): weight_kg is empty$/, (m) => `${name(m[1])}: falta el peso`],
    [/^(.+) local charges: none on file/, (m) => `Cargos locales de ${m[1]}: no hay ninguno registrado. Pregunta a la naviera`],
    [/^Demurrage: empty_return_date is empty$/, () => "Demoras: falta la fecha de devolución del vacío"],
    [/^Demurrage: free_days is empty and (.+) has no published standard/, (m) => `Demoras: faltan los días libres y ${m[1]} no publica un estándar. Búscalos en el booking`],
    [/^Demurrage: (\d+) late days, but (.+) has no daily rate/, (m) => `Demoras: ${late(m[1])}, pero ${m[2]} no tiene tarifa diaria registrada. Pregunta a la naviera`],
    [/^Demurrage: (\d+) of (\d+) late days have no rate on file for (.+), (\w+) (\d+) ft$/, (m) => `Demoras: ${m[1]} de ${late(m[2])} sin tarifa de ${m[3]}, ${w(m[4])}, ${m[5]} pies`],
    [/^(\w+) LCL storage, (\d+) days(, dangerous or oversized)?: no rate/, (m) => `${m[1]}, carga suelta, almacenaje de ${m[2]} días${m[3] ? ", peligrosa o sobredimensionada" : ""}: no hay tarifa registrada`],
    [/^(\w+) LCL (documentation|delivery|administration)(, dangerous or oversized)?: no rate/, (m) => `${m[1]}, carga suelta, ${{ documentation: "control documental", delivery: "entrega", administration: "administración y control" }[m[2]]}${m[3] ? ", peligrosa o sobredimensionada" : ""}: no hay tarifa registrada`],
    [/^OCUPA: the delivery rate covers/, () => "OCUPA: la tarifa de entrega cubre hasta 35 t"],
    [/^SSA: over 35 t or m3/, () => "SSA: arriba de 35 t o m³ la terminal cotiza la entrega caso por caso"],
    [/^(.+): no rate for (DRY|REEFER\w*|OPEN_TOP|FLAT_RACK|ISOTANK)$/, (m) => `${lineItem(m[1])}: no hay tarifa para ${w(m[2])}`],
    // to confirm
    [/^(.+): status (.+), rate dated (.+)$/, (m) => `${name(m[1])}: tarifa ${w(m[2])}, ${m[3] === "unknown" ? "sin fecha" : m[3] === "undated" ? "sin fecha" : `con fecha ${m[3]}`}`],
    [/^(.+): IVA not known, shown without it$/, (m) => `${name(m[1])}: no sé si lleva IVA; va sin IVA`],
    [/^Demurrage: (.+) does not publish its tariff/, (m) => `Demoras: ${m[1]} no publica su tarifa. Es un estimado; pide el monto a la naviera`],
    [/^Storage days: deconsolidation_date is empty/, () => "Almacenaje: falta la fecha de desconsolidación y usé la de piso o la de llegada. El real quizá sea menor"],
    [/^SSA: a piece with a side over/, () => "SSA: un bulto con un lado de más de 1.4 m, o de más de 3.5 t, puede necesitar una entrega especial que se cotiza caso por caso"],
    // possible extras
    [/^Washing the empty.*: MXN ([\d,.]+) per container/, (m) => `Lavado del vacío, si el patio lo pide: MXN ${m[1]} por contenedor en SSA. Otros patios cobran hasta 1,550`],
    [/^(.+) container guarantee, a refundable deposit: (.+)$/, (m) => `Garantía de contenedor de ${m[1]}, depósito reembolsable: ${name(m[2])}`],
    [/^(.+): USD ([\d.]+) per (\w+)$/, (m) => `${lineItem(m[1])}: USD ${m[2]} por ${w(m[3])}`],
    // notes
    [/^floor_date not given/, () => "Sin fecha de piso, usé la de llegada. Puede haber días de diferencia."],
    [/^OCUPA: left after the hour/, () => "OCUPA: salió después de la hora en que entró, así que sumé un día de almacenaje."],
    [/^OCUPA cuts days/, () => "OCUPA corta los días a la hora en que entró el contenedor. Si sale después de esa hora, es un día más de almacenaje."],
    [/^CONTECON doubles/, () => "CONTECON duplica el recargo de carga peligrosa en las clases IMO 1 y 7. Falta la clase IMO."],
    [/^SSA billed open top/, () => "SSA facturó los movimientos de open top al doble, así que llevan el recargo. El almacenaje no, porque no hay sobredimensión."],
    [/^(\w+): no surcharge applied for (\w+), as/, (m) => `${m[1]}: no apliqué recargo por ${w(m[2])}, porque no hay sobredimensión. Confírmalo con la terminal.`],
    [/^'(.+)' replaces these standard charges: (.+)\.$/, (m) => `${name(m[1])} reemplaza estos cargos: ${m[2].split(", ").map(w).join(", ")}.`],
    [/^The container touched the ground on a Sunday\. (\w+)/, (m) => `El contenedor tocó piso en domingo. ${m[1]} puede cobrar un recargo; no está incluido.`],
    [/^Public holidays are not detected/, () => "No detecto días festivos. Un movimiento en día festivo puede llevar recargo."],
    [/^No administration fee on file for (\w+)/, (m) => `No hay cargo de administración registrado en ${m[1]}.`],
    [/^Special cargo surcharges were not applied/, () => "No apliqué recargos de carga especial a las inspecciones y extras. Confírmalo con la terminal."],
    [/^The long stay surcharge was taken/, () => "Calculé el recargo de estadía larga sobre la tarifa normal. Con carga especial la terminal puede usar una mayor. Confírmalo."],
    [/^Shipper-owned container: it does not/, () => "El contenedor es del embarcador: no regresa a la naviera y no hay retorno de vacío."],
    [/^Shipper-owned container: no demurrage/, () => "El contenedor es del embarcador: no hay demoras."],
    [/^The client returns the empty/, () => "El cliente devuelve el vacío, así que no hay cargo de retorno. Si lo devuelve tarde, las demoras son a su cuenta."],
    [/^empty_yard is NONE/, () => "El contenedor no regresa a ningún patio, así que no hay retorno de vacío. Consigue la aprobación de la naviera por escrito."],
    [/^Empty return: not included, because the line delivers/, () => "No hay retorno de vacío: la naviera entrega a domicilio y su camión se lleva el vacío. Si te toca devolverlo, escribe el patio en Patio de devolución."],
    [/^Empty return ranges from ([\d,]+) to ([\d,]+) MXN/, (m) => `El retorno de vacío va de MXN ${m[1]} a ${m[2]}; usé el más alto.`],
    [/^empty_return_date not given: delivery_date/, () => "Sin fecha de devolución, usé la de entrega más 1 día."],
    [/^(.+): the rule for day 1/, (m) => `${m[1]}: no se sabe desde qué día cuenta las demoras; usé la fecha de descarga.`],
    [/^(.+): no separate demurrage scale for dangerous goods on file; the (\w+) scale/, (m) => `${m[1]}: no hay escala de demoras para carga peligrosa; usé la de ${w(m[2])}.`],
    [/^free_days not given: (.+)'s published standard of (\d+) days/, (m) => `Sin días libres, usé el estándar publicado de ${m[1]}: ${m[2]} días. El booking puede dar más.`],
    [/^SSA's printed rule 13/, () => "La regla 13 de SSA cobra todos los días a la tarifa del último tramo. En julio de 2026 facturó por tramos, como aquí. Si aplica la regla, el almacenaje sube."],
    [/^LCL: the consolidator holds/, () => "En carga suelta el consolidador tiene el contenedor: aquí no hay retorno de vacío ni demoras. Sus cargos (collect, desconsolidación) vienen en su factura."],
    // billable quantity and references
    [/^([\d.]+) m3 and ([\d.]+) t: billed as (\d+)/, (m) => `${m[1]} m³ y ${m[2]} t: se cobran ${m[3]} (lo mayor, hacia arriba, mínimo 9)`],
    [/^no comparable rate on file$/, () => "No hay una tarifa comparable registrada"],
    [/^(\+\d+%) on moves and storage(?: = (MXN [\d,.]+))?, as at (.+)$/, (m) => `${m[1]} en movimientos y almacenaje${m[2] ? ` = ${m[2]}` : ""}, como en ${m[3]}`],
    [/^((?:MXN|USD) [\d,.]+) per (.*?) \((.+)\)(?: x (\S+) = ((?:MXN|USD) [\d,.]+)|, quantity not known)$/, (m) => `${m[1]} por ${w(m[2])} (${place(m[3])})${m[4] ? ` x ${m[4]} = ${m[5]}` : ", sin cantidad"}`],
  ];
  function place(s) {
    const i = s.indexOf(", "), rest = s.slice(i + 2);
    if (i > 0 && NAMES[rest]) return `${s.slice(0, i)}, ${NAMES[rest]}`;
    return s.split(", ").map((x) => NAMES[x] ?? x.replace(/\bDRY\b|\bREEFER\w*|\bOPEN_TOP\b|\bFLAT_RACK\b|\bISOTANK\b|\bSPECIAL\b|\bDANGEROUS\b/g, w).replace(/ ft$/, " pies")).join(", ");
  }
  function lineItem(s) {  // "Maersk Equipment Handling Import"
    const c = Object.keys(NAMES).filter((k) => s.endsWith(" " + k)).sort((a, b) => b.length - a.length)[0];
    return c ? `${s.slice(0, -c.length - 1)}, ${NAMES[c]}` : s;
  }
  function find(list, s) { for (const [re, to, field] of list) { const m = re.exec(s); if (m) return [to(m), field === 1 ? m[1] : field]; } return null; }
  // names copied from invoices have no accents
  const accents = (s) => s.replace(/cion\b/g, "ción").replace(/\b(cami)o(n)\b/gi, "$1ó$2").replace(/lectronic/g, "lectrónic").replace(/\b(c)odigo/gi, "$1ódigo").replace(/estadia/g, "estadía").replace(/vehiculo/g, "vehículo").replace(/publico/g, "público").replace(/clasica/g, "clásica");
  function name(s) { return NAMES[s] ?? find(ITEMS, s)?.[0] ?? accents(s); }
  return { name, unit: w, message: (s) => (find(MESSAGES, s)?.[0] ?? s).replace("Lazaro Cardenas", "Lázaro Cárdenas"), field: (s) => find(MESSAGES, s)?.[1], known: (s) => !!find(MESSAGES, s) };
})();
