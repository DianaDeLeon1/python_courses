print('Hola "mundo" ')
ingles = "I'm Diana"

multiples = """Hola
Mundo
desde 
las
comillas
triples"""

print(ingles)
print(multiples)

palabra = "Murcielago"
print(len(palabra))

texto = " Este curso es de fundamenteos de Python"
estaIncluida = "Python" in texto
print(estaIncluida)

noEstaIncluida = "JavaScript" not in texto 
print(noEstaIncluida)


mayuscula = texto.upper()
print(mayuscula)
minuscula = texto.lower()
print(minuscula)

espacios = "        Este es el texto      "
sinEspacios = espacios.strip()
print(espacios)
print(sinEspacios)