
Sistema de reservas de un hospedaje de ocho habitaciones.

- Habitaciones 1 a 4: $90.000 por noche
- Habitaciones 5 a 8: $140.000 por noche
- Descuento del 10 % para reservas de 5 noches o más
- Un solo periodo: una habitación solo puede tener una reserva activa


# ---------------------------------------------------------------
# DATOS
# ---------------------------------------------------------------
TARIFA_BAJA = 90000
TARIFA_ALTA = 140000
DESCUENTO = 0.10
NOCHES_PARA_DESCUENTO = 5

# Tarifas por habitación: {numero: tarifa}
tarifas = {}
for numero in range(1, 9):
    tarifas[numero] = TARIFA_BAJA if numero <= 4 else TARIFA_ALTA

# Reservas activas: {numero_habitacion: {datos de la reserva}}
reservas = {}


# ---------------------------------------------------------------
# FUNCIONES AUXILIARES
# ---------------------------------------------------------------
def formato_dinero(valor):
    """Devuelve el valor como $1.234.567,50 (formato colombiano)."""
    texto = f"{valor:,.2f}"                      # 1,234,567.50
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    if texto.endswith(",00"):                    # quitar decimales si son cero
        texto = texto[:-3]
    return "$" + texto


def leer_entero(mensaje, minimo=None, maximo=None):
    """Pide un número entero por teclado hasta que sea válido."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("  Error: ingrese un número entero válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"  Error: el valor debe ser mayor o igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"  Error: el valor debe ser menor o igual a {maximo}.")
        else:
            return valor


def leer_decimal(mensaje, minimo=0):
    """Pide un número decimal por teclado hasta que sea válido."""
    while True:
        try:
            valor = float(input(mensaje).replace(",", "."))
        except ValueError:
            print("  Error: ingrese un número válido (ej: 15000 o 15000.50).")
            continue
        if valor < minimo:
            print(f"  Error: el valor debe ser mayor o igual a {minimo}.")
        else:
            return valor


def leer_texto(mensaje):
    """Pide un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("  Error: este campo no puede estar vacío.")


def calcular_total(numero_habitacion, noches, cargo_adicional):
    """Calcula subtotal, descuento y total de una reserva."""
    tarifa = tarifas[numero_habitacion]
    subtotal = (tarifa + cargo_adicional) * noches
    descuento = subtotal * DESCUENTO if noches >= NOCHES_PARA_DESCUENTO else 0
    total = subtotal - descuento
    return subtotal, descuento, total


def mostrar_reserva(numero, datos):
    """Imprime los datos de una reserva."""
    print(f"  Habitación {numero}")
    print(f"    Huésped:          {datos['huesped']}")
    print(f"    Noches:           {datos['noches']}")
    print(f"    Tarifa por noche: {formato_dinero(tarifas[numero])}")
    print(f"    Cargo adicional:  {formato_dinero(datos['cargo'])} por noche")
    print(f"    Subtotal:         {formato_dinero(datos['subtotal'])}")
    print(f"    Descuento (10%):  {formato_dinero(datos['descuento'])}")
    print(f"    TOTAL:            {formato_dinero(datos['total'])}")


# ---------------------------------------------------------------
# OPCIONES DEL MENÚ
# ---------------------------------------------------------------
def consultar_disponibilidad():
    """1. Disponibilidad y tarifas de las ocho habitaciones."""
    print("\n--- DISPONIBILIDAD Y TARIFAS ---")
    print(f"{'Hab.':<6}{'Tarifa/noche':<16}{'Estado'}")
    for numero in tarifas:
        estado = "Ocupada" if numero in reservas else "Libre"
        print(f"{numero:<6}{formato_dinero(tarifas[numero]):<16}{estado}")


def registrar_reserva():
    """2 y 3. Registrar una reserva y calcular el total."""
    print("\n--- REGISTRAR RESERVA ---")
    huesped = leer_texto("Nombre del huésped: ")
    habitacion = leer_entero("Número de habitación (1-8): ", 1, 8)

    if habitacion in reservas:
        print(f"  Error: la habitación {habitacion} está ocupada.")
        return

    noches = leer_entero("Número de noches: ", 1)
    cargo = leer_decimal("Cargo adicional por noche (0 si no hay): ", 0)

    subtotal, descuento, total = calcular_total(habitacion, noches, cargo)
    reservas[habitacion] = {
        "huesped": huesped,
        "noches": noches,
        "cargo": cargo,
        "subtotal": subtotal,
        "descuento": descuento,
        "total": total,
    }

    print("\n  Reserva registrada con éxito:")
    mostrar_reserva(habitacion, reservas[habitacion])


def consultar_reservas():
    """4a. Mostrar todas las reservas activas."""
    print("\n--- RESERVAS ACTIVAS ---")
    if not reservas:
        print("  No hay reservas registradas.")
        return
    for numero in sorted(reservas):
        mostrar_reserva(numero, reservas[numero])
        print()


def buscar_por_habitacion():
    """4b. Buscar la reserva de una habitación."""
    print("\n--- BUSCAR POR HABITACIÓN ---")
    habitacion = leer_entero("Número de habitación (1-8): ", 1, 8)
    if habitacion in reservas:
        mostrar_reserva(habitacion, reservas[habitacion])
    else:
        print(f"  La habitación {habitacion} está libre (sin reserva).")


def modificar_huesped():
    """5. Cambiar el nombre del huésped mostrando antes y después."""
    print("\n--- MODIFICAR NOMBRE DEL HUÉSPED ---")
    habitacion = leer_entero("Número de habitación (1-8): ", 1, 8)
    if habitacion not in reservas:
        print(f"  Error: la habitación {habitacion} no tiene reserva.")
        return

    antes = reservas[habitacion]["huesped"]
    nuevo = leer_texto("Nuevo nombre del huésped: ")
    reservas[habitacion]["huesped"] = nuevo

    print(f"  ANTES:   {antes}")
    print(f"  DESPUÉS: {nuevo}")


def cancelar_reserva():
    """6. Cancelar una reserva y liberar la habitación."""
    print("\n--- CANCELAR RESERVA ---")
    habitacion = leer_entero("Número de habitación (1-8): ", 1, 8)
    if habitacion not in reservas:
        print(f"  Error: no existe una reserva en la habitación {habitacion}.")
        return

    huesped = reservas[habitacion]["huesped"]
    print(f"  ANTES:   Habitación {habitacion} - Ocupada por {huesped}")
    del reservas[habitacion]
    print(f"  DESPUÉS: Habitación {habitacion} - Libre")


def mostrar_resumen():
    """7. Resumen: reservas activas, habitaciones libres y valor total."""
    print("\n--- RESUMEN ---")
    activas = len(reservas)
    libres = len(tarifas) - activas
    valor_total = sum(r["total"] for r in reservas.values())

    print(f"  Reservas activas:     {activas}")
    print(f"  Habitaciones libres:  {libres}")
    print(f"  Valor total vigente:  {formato_dinero(valor_total)}")


# ---------------------------------------------------------------
# MENÚ PRINCIPAL
# ---------------------------------------------------------------
def mostrar_menu():
    print("\n==============================")
    print("   HOSPEDAJE - RESERVAS")
    print("==============================")
    print("1. Consultar disponibilidad y tarifas")
    print("2. Registrar reserva")
    print("3. Consultar todas las reservas")
    print("4. Buscar reserva por habitación")
    print("5. Modificar nombre del huésped")
    print("6. Cancelar reserva")
    print("7. Ver resumen")
    print("8. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = leer_entero("Elija una opción: ")

        if opcion == 1:
            consultar_disponibilidad()
        elif opcion == 2:
            registrar_reserva()
        elif opcion == 3:
            consultar_reservas()
        elif opcion == 4:
            buscar_por_habitacion()
        elif opcion == 5:
            modificar_huesped()
        elif opcion == 6:
            cancelar_reserva()
        elif opcion == 7:
            mostrar_resumen()
        elif opcion == 8:
            print("\nGracias por usar el sistema. ¡Hasta pronto!")
            break
        else:
            print("  Opción no válida. Elija un número del 1 al 8.")


main()
