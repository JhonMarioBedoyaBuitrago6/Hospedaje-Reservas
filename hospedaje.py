"""
Sistema de reservas de un hospedaje de ocho habitaciones.

- Habitaciones 1 a 4: $90.000 por noche
- Habitaciones 5 a 8: $140.000 por noche
- Descuento del 10 % para reservas de 5 noches o más
- Un solo periodo: una habitación solo puede tener una reserva activa
"""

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


# ---------------------------------------------------------------
# MENÚ PRINCIPAL
# ---------------------------------------------------------------
def mostrar_menu():
    print("\n==============================")
    print("   HOSPEDAJE - RESERVAS")
    print("==============================")
    print("1. Consultar disponibilidad y tarifas")
    print("8. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = leer_entero("Elija una opción: ")

        if opcion == 1:
            consultar_disponibilidad()
        elif opcion == 8:
            print("\nGracias por usar el sistema. ¡Hasta pronto!")
            break
        else:
            print("  Opción no válida.")
