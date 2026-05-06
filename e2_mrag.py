import pyfiglet
titulo = pyfiglet.figlet_format("Marlon Astun")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW )

def concatenar_proyectos(p1, p2,  p3):
    resultado = p1 + " | " + p2 + " | " + p3
    return resultado

proyecto1 = input("😎 Nombre del proyecto 1: ")
proyecto2 = input("😶 Nombre del proyecto 2: ")
proyecto3 = input("🥸 Nombre del proyecto 3: ")

lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

print("📘 Proyecto activos:", lista)