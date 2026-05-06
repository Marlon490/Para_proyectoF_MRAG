import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.WHITE)

from rich.console import Console
console = Console()

menu = []

print("📝 Bienvenido al Sistema de Menú de Restaurante\n")

while True:
    print("\nSeleccione una opcion:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menu actual")
    print("4. Salir")

    opcion = input("Ingrese el numero de la opcion deseada: ")

    if opcion == "1":
        nuevo_plato = input("Ingrese el nombre del plato a agregar:").strip()
        menu.append(nuevo_plato)
        print(f"✅ Plato '{nuevo_plato}' agregado correctamente al menu.")

    elif opcion == "2":
        eliminar_plato =input("Ingrese el nombre del plato a eliminar: ").strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f" 🥛 Plato '{eliminar_plato}' eliminado del menu.")
        else:
            print(f" ⚠ El Plato '{eliminar_plato}' no se encuentra en el menu.")

    elif opcion == "3":
        if len(menu) == 0:
            print("📭 El menu esta vacio. No hay platos registrados.")
        else:
            print("\n 🍽 Menu del Restaurante:")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}, {plato}")

    elif opcion == "4":
        print("👋 Gracias por usar el sistema. ¡Hasta pronto!")
        break

    else:
        print("❌ Opcion invalida. Por favor ingrese un numero del 1 al 4.")