#ind     012345...etc´
texto = "Este es un texto"

print(texto[0])
print(texto[4])

#Slice
print(texto[0:4])
print(texto[0:16])
print(texto[:7])
print(texto[5:])
print(texto[5:-2])

curso = "Este curso de de JavaScript"
print(curso)
print(curso.replace("JavaScript", "Python"))

#Split
textoDividido = texto.split(" ")
print(textoDividido)

#Normalización 

texto2 = "Este texto tiene MAYUSCULAS y minusculas y necesito encontrar ciertas palabras"
print("mayusculas".lower() in texto2.lower())