import re

with open("el_quijote.txt", "r", encoding="latin-1") as file:
    texto = file.read()
    
años = re.findall(r"\b\d{4}\b", texto)

palabras_6_letras = re.findall(r"\b\w{6}\b", texto)

print(f"Se encontraron {len(años)} años en el texto.")
print("Palabras de 6 letras:", palabras_6_letras[:100])