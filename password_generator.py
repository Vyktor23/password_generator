import random
import string
import json
import os
import datetime
import time
from colorama import init, Fore, Back, Style
import pyperclip

init(autoreset=True)

HISTORIAL_FILE = "passwords.json"
COMMON_PASSWORDS_FILE = "common_passwords.txt"

# Crear archivos si no existen
if not os.path.exists(HISTORIAL_FILE):
    with open(HISTORIAL_FILE, "w") as f:
        json.dump([], f)

if not os.path.exists(COMMON_PASSWORDS_FILE):
    with open(COMMON_PASSWORDS_FILE, "w") as f:
        f.write("123456\npassword\n123456789\nqwerty\nabc123\n")

with open(COMMON_PASSWORDS_FILE, "r") as f:
    comunes = {line.strip() for line in f}

def generar_contraseña(longitud, mayusculas=True, minusculas=True, numeros=True, simbolos=True, palabra_especifica=""):
    caracteres = ""
    lista_forzada = []

    if mayusculas:
        caracteres += string.ascii_uppercase
        lista_forzada.append(random.choice(string.ascii_uppercase))
    if minusculas:
        caracteres += string.ascii_lowercase
        lista_forzada.append(random.choice(string.ascii_lowercase))
    if numeros:
        caracteres += string.digits
        lista_forzada.append(random.choice(string.digits))
    if simbolos:
        caracteres += string.punctuation
        lista_forzada.append(random.choice(string.punctuation))

    if palabra_especifica:
        base = palabra_especifica
        extra = ''.join(random.choice(caracteres) for _ in range(max(0, longitud - len(base))))
        password = ''.join(random.sample(base + extra, len(base + extra)))
    else:
        restantes = longitud - len(lista_forzada)
        password = lista_forzada + [random.choice(caracteres) for _ in range(restantes)]
        random.shuffle(password)
        password = ''.join(password)

    return password

def guardar_historial(password):
    try:
        with open(HISTORIAL_FILE, "r") as f:
            historial = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        historial = []

    historial.append({
        "password": password,
        "fecha": str(datetime.datetime.now())
    })

    with open(HISTORIAL_FILE, "w") as f:
        json.dump(historial, f, indent=2)

def mostrar_historial():
    try:
        with open(HISTORIAL_FILE, "r") as f:
            historial = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        historial = []

    if historial:
        print(Fore.CYAN + "\n🔒 Últimas contraseñas generadas:")
        for entry in historial[-5:]:
            print(f"{entry['fecha']} - {entry['password']}")

def input_si_no(prompt):
    while True:
        res = input(Fore.CYAN + prompt + " [S/N]: " + Style.RESET_ALL).strip().upper()
        if res in ("S", "N"):
            return res == "S"
        print(Fore.YELLOW + "Por favor ingresa 'S' para Sí o 'N' para No.")

def main():
    print(Fore.CYAN + "="*60)
    print(Back.MAGENTA + Fore.WHITE + Style.BRIGHT + "           🔐 GENERADOR DE CONTRASEÑAS SEGURAS 🔐           ")
    print(Fore.CYAN + "="*60 + "\n")

    # Longitud
    while True:
        try:
            longitud = int(input(Fore.CYAN + "Ingrese la longitud de la contraseña (mínimo 8, máximo 512): " + Style.RESET_ALL))
            if 8 <= longitud <= 512:
                break
            print(Fore.YELLOW + "⚠️  Ingresa un valor entre 8 y 512.")
        except ValueError:
            print(Fore.RED + "Por favor ingresa un número válido.")

    # Opciones de caracteres
    print(Fore.MAGENTA + "\nOpciones de inclusión de caracteres:")
    mayus = input_si_no("🔹 Incluir mayúsculas")
    minus = input_si_no("🔹 Incluir minúsculas")
    nums = input_si_no("🔹 Incluir números")
    symb = input_si_no("🔹 Incluir símbolos")
    palabra_especifica = ""
    if input_si_no("🔹 ¿Deseas incluir un número o palabra específica?"):
        palabra_especifica = input(Fore.CYAN + "Ingresa el número o palabra: " + Style.RESET_ALL)

    # Mostrar parámetros seleccionados
    print(Fore.MAGENTA + "\n🔹 Parámetros seleccionados:")
    print(Fore.WHITE + "-"*40)
    print(f"{'Longitud':15}: {Fore.YELLOW}{longitud}")
    print(f"{'Mayúsculas':15}: {Fore.YELLOW}{'Sí' if mayus else 'No'}")
    print(f"{'Minúsculas':15}: {Fore.YELLOW}{'Sí' if minus else 'No'}")
    print(f"{'Números':15}: {Fore.YELLOW}{'Sí' if nums else 'No'}")
    print(f"{'Símbolos':15}: {Fore.YELLOW}{'Sí' if symb else 'No'}")
    print(f"{'Palabra/Frase':15}: {Fore.YELLOW}{palabra_especifica if palabra_especifica else 'Ninguna'}")
    print(Fore.WHITE + "-"*40 + "\n")

    # Temporizador de carga
    print(Fore.YELLOW + "Generando contraseña segura ", end="")
    for _ in range(15):
        print(Fore.YELLOW + ".", end="", flush=True)
        time.sleep(0.15)
    print("\n")

    password = generar_contraseña(longitud, mayus, minus, nums, symb, palabra_especifica)
    pyperclip.copy(password)
    guardar_historial(password)

    # Mostrar contraseña generada
    print(Fore.CYAN + "="*60)
    print(Fore.GREEN + "✅ CONTRASEÑA GENERADA: " + Fore.LIGHTMAGENTA_EX + password)
    print(Fore.CYAN + "="*60 + "\n")
    print(Fore.YELLOW + "La contraseña ha sido copiada al portapapeles.")

    mostrar_historial()

if __name__ == "__main__":
    main()
