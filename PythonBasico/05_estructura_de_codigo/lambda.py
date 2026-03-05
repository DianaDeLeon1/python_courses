#Lambda es una función pequeña y anónima que puede tener muchos argumentos, pero sólo una expresión

#Sintaxis lambda argumentos : expresión
"""
x = lambda a,b : a+b
print(x(5,2))"""

def miFuncion(n):
    return lambda a : a * n

duplicador = miFuncion(2)
triplicador = miFuncion(3)
quituplicador = miFuncion(5)

print(duplicador(5))
print(triplicador(5))
print(quituplicador(5))