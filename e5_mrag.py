import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN)

from rich.console import Console
console = Console()

def mostrartareas(t1, t2, t3, t4):
    resumen = "Tareas asignadas:\n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen

tarea1 = input("😉 Ingrese tarea 1: ")
tarea2 = input("😁 Ingrese tarea 2: ")
tarea3 = input("🤔 Ingrese tarea 3: ")
tarea4 = input("🤥 Ingrese tarea 4: ")

resultado = mostrartareas(tarea1, tarea2, tarea3, tarea4)
print("😮‍💨 Resumen de tareas:\n" + resultado)