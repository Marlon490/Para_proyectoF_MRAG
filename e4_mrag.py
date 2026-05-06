import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN)

from rich.console import Console
console = Console()

def generar_correo(nombre, apellido, dominio):
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
dominio = input("Ingrese el dominio de la empresa (ej: empresa.com): ")
correo_final = generar_correo(nombre, apellido, dominio)

print("Su correo institucional es: ", correo_final)