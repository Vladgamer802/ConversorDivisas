"""
=====================================================
 Conversor de Divisas - Proyecto Python Básico
 Autor: Tu Nombre
 Fecha: 2025
 Descripción:
 Programa que convierte entre distintas monedas (EUR, USD, ARS, MXN),
 guarda un historial de conversiones y permite gestionarlo.
=====================================================
"""

import os
import time

# --- Base de datos de tasas de conversión respecto al Euro ---
TASAS = {
    "EUR": 1.0,
    "USD": 1.09,     # 1 EUR = 1.09 USD
    "ARS": 1170.0,   # 1 EUR = 1170 ARS
    "MXN": 19.6,     # 1 EUR = 19.6 MXN
    "JPY": 163.2,    # 1 EUR = 163.2 JPY
}

# --- Archivo para guardar el historial ---
ARCHIVO_HISTORIAL = "historial.txt"


# === Funciones de conversión ===
def convertir(cantidad, desde, hacia):
    """Convierte entre dos monedas usando las tasas definidas."""
    if desde not in TASAS or hacia not in TASAS:
        return None
    cantidad_eur = cantidad / TASAS[desde]
    resultado = cantidad_eur * TASAS[hacia]
    return resultado


# === Funciones de historial ===
def guardar_en_historial(texto):
    """Guarda una línea en el archivo de historial."""
    with open(ARCHIVO_HISTORIAL, "a", encoding="utf-8") as f:
        f.write(texto + "\n")


def mostrar_historial():
    """Muestra el historial guardado."""
    if not os.path.exists(ARCHIVO_HISTORIAL):
        print("\n No hay historial guardado.")
        return
    print("\n=== HISTORIAL DE CONVERSIONES ===")
    with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
        lineas = f.readlines()
        if not lineas:
            print("No hay conversiones registradas.")
        else:
            for linea in lineas:
                print(" -", linea.strip())


def limpiar_historial():
    """Elimina todo el historial."""
    if os.path.exists(ARCHIVO_HISTORIAL):
        os.remove(ARCHIVO_HISTORIAL)
        print("\n Historial borrado correctamente.")
    else:
        print("\nNo hay historial que borrar.")


# === Funciones del programa ===
def mostrar_monedas():
    """Muestra las monedas disponibles."""
    print("\n Monedas disponibles:")
    for moneda in TASAS.keys():
        print(" -", moneda)
    print()


def convertir_divisa():
    """Realiza una conversión entre dos monedas."""
    mostrar_monedas()
    try:
        cantidad = float(input("Cantidad a convertir: "))
        desde = input("Desde (ej: EUR): ").upper()
        hacia = input("Hacia (ej: USD): ").upper()

        resultado = convertir(cantidad, desde, hacia)
        if resultado is None:
            print("Moneda no válida.")
            return

        texto = f"{cantidad:.2f} {desde} = {resultado:.2f} {hacia}"
        print("\n Resultado:", texto)

        guardar_en_historial(texto)

    except ValueError:
        print("Por favor, introduce un número válido.")


def agregar_moneda():
    """Permite agregar una nueva moneda manualmente."""
    nombre = input("Código de la nueva moneda (ej: GBP): ").upper()
    if nombre in TASAS:
        print("Esa moneda ya existe.")
        return
    try:
        valor = float(input(f"¿Cuántos {nombre} equivale a 1 EUR?: "))
        TASAS[nombre] = valor
        print(f"Moneda {nombre} agregada correctamente.")
    except ValueError:
        print("Valor inválido, intenta de nuevo.")


# === Menú principal ===
def menu():
    while True:
        print("\n" + "=" * 45)
        print("         CONVERSOR DE DIVISAS (PYTHON)")
        print("=" * 45)
        print("1. Realizar conversión")
        print("2. Ver historial de conversiones")
        print("3. Limpiar historial")
        print("4. Ver monedas disponibles")
        print("5. Agregar nueva moneda")
        print("6. Salir")

        opcion = input("\nElige una opción (1-6): ")

        if opcion == "1":
            convertir_divisa()
        elif opcion == "2":
            mostrar_historial()
        elif opcion == "3":
            limpiar_historial()
        elif opcion == "4":
            mostrar_monedas()
        elif opcion == "5":
            agregar_moneda()
        elif opcion == "6":
            print("\n¡Gracias por usar el conversor!")
            time.sleep(1)
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


# === Punto de entrada ===
if __name__ == "__main__":
    menu()
