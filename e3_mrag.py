import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.MAGENTA )

from rich.console import Console
console = Console()

def calcular_pago(horas, tarifa):
    total = horas * tarifa
    return total
horas = float(input("🤟 Ingrese cantidad de horas trabajadas: "))
tarifa = float(input("👊 Ingrese tarifa por hora: "))
pago = calcular_pago(horas, tarifa)
print("🎉 El pago total es: Q",pago)