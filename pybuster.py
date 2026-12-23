import requests
import os
import argparse



parser = argparse.ArgumentParser(description="Look for endpoints")

parser.add_argument("-u", "--url", type=str, required=True, help="URL objetivo")
parser.add_argument("-w", "--wordlist", type=str, required=True, help="Ruta de la wordlist")
parser.add_argument("-v", "--verbose", action="store_true", help="Mostrar informacion detallada")
parser.add_argument("-o", "--output", type=str, help="Nombre del archivo donde guardar los resultados")

args = parser.parse_args()

url = args.url
wordlist = args.wordlist
is_verbose = args.verbose
output = args.output

if not os.path.exists(wordlist):
    print("La wordlist no existe")
    exit()

with open(wordlist, "r") as file:
    words = file.read().splitlines()

print("\starting scan...\n")

for word in words:

    target = url.rstrip("/") + "/" + word

    try:
        response = requests.get(target, timeout=5)

        if is_verbose:
            print(f"\n[INFO] URL: {target}")
            print(f"[INFO] Status: {response.status_code}")
            print(f"[INFO] Headers: {response.headers}")
            print(f"[INFO] Content-Type: {response.headers.get('Content-Type')}")
            print(f"[INFO] Content-Length: {len(response.content)}")
        else:
            if response.status_code != 404:
                print(f"[{response.status_code}] {target}")

        if output and response.status_code != 404:
            with open(output, "a") as nigga:
                nigga.write(f"[{response.status_code}] {target}\n")

    except requests.exceptions.RequestException:
        print(f"[ERROR] No se pudo conectar con {target}")

print("\nEscaneo terminado.")
