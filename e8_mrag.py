import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.BLUE)

from rich.console import Console
console = Console()

inventario = []

print("Bienvenido al Sistema de Gestion de Ferreteria\n")

while True:
    print("Seleccione una opcion: ")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Mostrar inventario")
    print("4. Salir")

    opcion = input("Ingrese el numero de la opcion deseada: ")

    if opcion == "1":
        producto = input("Ingrese el nombre del prodcuto a agregar: ").strip()
        inventario.append(producto)
        print(f"✅ Producto '{producto}' agregado al inventario.\n")

    elif opcion == "2":
        producto = input("Ingrese el nombre del producto a eliminar: ").strip()
        if producto in inventario:
            inventario.remove(producto)
            print(f"Producto '{producto}' eliminado del inventario.\n")
        else:
            print(f"El producto '{producto}' no se encuentra en el inventario.\n")

    elif opcion == "3":
        if len(inventario) == 0:
            print("El inventario esta vacio.\n")
        else:
            print("\n Inventario actual:")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}. {producto}")
                print()

    elif opcion == "4":
        print("👋 Gracias por usar el sistema de ferretria. ¡Hasta pronto!")
        break
    else:
        print("❌ Opcion invalida. Ingrese un numero del 1 al 4.\n")








