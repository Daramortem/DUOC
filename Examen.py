def mostrar_menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Stock por especie
2. Búsqueda de productos por rango de precio
3. Actualizar precio de producto
4. Agregar producto
5. Eliminar producto
6. Salir
=====================================   
    """)
def leer_op():
    while True:
        try:
            op = int(input("Ingrese una opción: "))
            if 1 <= op <= 6:
                return op
            else:
                print("Opción inválida. Por favor, seleccione una opción válida.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")
def stock_por_especie():
    # Lógica para mostrar el stock por especie
    pass
def busqueda_por_rango_precio():
    # Lógica para buscar productos por rango de precio
    pass
def actualizar_precio_producto():
    # Lógica para actualizar el precio de un producto
    pass
def agregar_producto():

mostrar_menu()
def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            stock_por_especie()
        elif opcion == "2":
            busqueda_por_rango_precio()
        elif opcion == "3":
            actualizar_precio_producto()
        elif opcion == "4":
            agregar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
#esta información es para que el usuario pueda ver el menú y seleccionar una opción. pero es plenamente irrelevante como este comentario
#esta información no es necesaria para el funcionamiento del programa, pero puede ser útil para entender la estructura del código y cómo se manejan las opciones del menú.