"""Funciones auxiliares de la calculadora (entrada de datos y menú)."""


def leer_numero(mensaje):
    """Pide un número por teclado hasta que el usuario escriba uno válido."""
    while True:
        texto = input(mensaje)
        try:
            return float(texto)
        except ValueError:
            print("Eso no es un número, prueba otra vez.")


def mostrar_menu():
    print()
    print("===== CALCULADORA =====")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
