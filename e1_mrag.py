import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.RED )

from rich.console import Console
console = Console()

def calcular_horas_totales(lunes, martes, miercoles, jueves, viernes):
    total = lunes + martes + miercoles + jueves + viernes
    return total

lunes = float(input("🤪 Ingrese las horas trabajadas el lunes: "))
martes = float(input("🤗 Ingrese las horas trabajadas el martes: "))
miercoles = float(input("🥱 Ingrese las horas trabajadas el miercoles: "))
jueves = float(input("🙀Ingrese las horas trabajadas el jueves: "))
viernes = float(input("👌Ingrese las horas trabajadas el viernes: "))

total_semana = calcular_horas_totales(lunes, martes, miercoles, jueves, viernes)

console.print("🤡 Total de horas trabajadas en la semana:", total_semana)