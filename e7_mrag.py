import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.CYAN)

from rich.console import Console
console = Console()

catalogo = []
print("Bienvenido al Sistema de Gestión de Biblioteca\n")

while True:

    print("Seleccione una opción:")
    print("1. Agregar un libro")
    print("2. Eliminar un libro")
    print("3. Mostrar catálogo de libros")
    print("4. Salir")

    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":
        libro = input("Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"✅ Libro '{libro}' agregado al catalogo. \n")

    elif opcion == "2":
        libro = input("Ingrese el nombre del libro a eliminar: ").strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"🥛 Libro '{libro}' eliminado del catalogo.\n")
        else:
            print(f"⚠ El libro '{libro}' no se encuentra en el catalogo.\n")

    elif opcion == "3":
        if len(catalogo) == 0:
            print("📭 El catalogo esta vacio. No hay libros registrados.\n")
        else:
            print("\n Catalogo de Libros:")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}, {libro}")
            print()
    elif opcion == "4":
        print("👋 Gracias por usar el sistema de biblioteca. ¡Hasta pronto!")
        break

    else:
        print("❌ Opcion invalida. Ingrese un numero del 1 al 4.\n")


