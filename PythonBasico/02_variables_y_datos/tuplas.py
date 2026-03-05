#Colecciones ordenadas, inmutables, permite duplicados

#Indices        0           1           2       3
tecnologias = ("Python", "JavaScript", "Go", "Python")
print(tecnologias)
print(tecnologias[1])
print(len(tecnologias))

print(type(tecnologias))

#tupla de un elemento
fruta = ("Manzana",)
print(type(fruta))

#Distitntos tipos de datos

tupla = ("Python", 5, True)
print(tupla)
print(type(tupla))

#Desempaquetar una colección
x, y, z = tupla
print(x)
print(y)
print(z)

tupla1 = (1, 2, 3)
tupla2 = (3, 4, 5)
tupla3 = tupla1 + tupla2
print(tupla3)

print(tupla * 2)

for item in tupla:
    print(item)

print("________________")
#Ya que las tuplas son inmutables, para poder modificar una podemos convertirla a lista y luego regresarla a tupla

tuplaAModificar = ("Python", "JavaScript", "Go")
listaComodin = list(tuplaAModificar)
print(listaComodin)
listaComodin.append("ReactJs")
tuplaAModificar = tuple(listaComodin)
print(tuplaAModificar)