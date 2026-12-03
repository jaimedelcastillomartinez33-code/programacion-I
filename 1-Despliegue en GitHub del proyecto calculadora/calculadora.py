"""Calculadora por consola que usa el paquete 'paquete'."""
from paquete import sumar, restar, multiplicar, dividir, leer_numero, mostrar_menu

OPERACIONES = {
    "1": ("+", sumar),
    "2": ("-", restar),
    "3": ("*", multiplicar),
    "4": ("/", dividir),
}


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        if opcion == "5":
            print("¡Hasta luego!")
            break
        if opcion not in OPERACIONES:
            print("Opción no válida.")
            continue
        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")
        simbolo, funcion = OPERACIONES[opcion]
        try:
            print(f"Resultado: {a} {simbolo} {b} = {funcion(a, b)}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
