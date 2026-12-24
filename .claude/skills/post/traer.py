"""Rearma en el contenedor las miniaturas que la iMac imprimió por trozos (ver SKILL.md, paso 3).
Uso: python3 -I traer.py <carpeta de transcripciones de la sesión> <carpeta de salida>
La iMac recorta cada salida a unos 29 KB: imprimir {"id": "<webp en base64>"} en trozos de 28000
caracteres, cada uno seguido de una línea «@@00», «@@01»…, y al final su sha256 para comparar."""
import base64
import glob
import hashlib
import json
import re
import sys

partes = {}


def ver(o):
    if isinstance(o, str):
        for m in re.finditer(r"(?:^|\n)([^\n]{200,})\n+@@(\d\d)", o):
            partes[m[2]] = m[1]
    elif isinstance(o, dict):
        for v in o.values():
            ver(v)
    elif isinstance(o, list):
        for v in o:
            ver(v)


for f in sorted(glob.glob(sys.argv[1] + "/**/*.jsonl", recursive=True)):
    for linea in open(f, errors="ignore"):
        if "@@" in linea:
            try:
                ver(json.loads(linea))
            except ValueError:
                pass
for f in glob.glob(sys.argv[1] + "/**/tool-results/*", recursive=True):
    ver(open(f, errors="ignore").read())
s = "".join(partes[k] for k in sorted(partes))
print(len(s), hashlib.sha256(s.encode()).hexdigest())
for k, v in json.loads(s).items():
    if re.fullmatch(r"[a-z0-9_-]+", k):
        open(f"{sys.argv[2]}/{k}.webp", "wb").write(base64.b64decode(v))
        print(k)
