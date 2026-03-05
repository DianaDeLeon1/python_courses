#Las listas son ordenadas, modificables y permiten valores duplicados


#Indices:  0           1           2            3
"""frutas = ["Manzana", "Naranja", "Mandarina", "Naranja"]
print(frutas)
print(type(frutas))
print(frutas[1])

frutas[1] = "Banana"

print(frutas[1])
print(frutas)

lista = ["Diana", 5, True]
print(lista)
print(type(lista))

print(len(lista))
print(len(frutas))

print(frutas[0:2])
print(frutas[:2])
print(frutas[0:])

if "Manzana" in frutas:
    print("La manzana está dentro de las frutas")"""

#Métodos 
#Indices:    0        1    2
vehiculos = ["Auto", "Moto", "Avión"]

#Append (agregar un elemento al final de la lista)
vehiculos.append("Barco")
print(vehiculos)

#Insert (agregar elemento en el indice seleccionado)
vehiculos.insert(1, "Bicicleta")
print(vehiculos)

#Remove (Eliminar elemento)
vehiculos.remove("Auto")
print(vehiculos)

#Pop (Elimina elemento con indice)
vehiculos.pop(1)
print(vehiculos)

#Sort (Odenar)
vehiculos.sort()
print(vehiculos)

#Reverse (ordena a la inversa)
vehiculos.reverse()
print(vehiculos)

#Unir listas 
coleccion1 = [1,2,3]
coleccion2 = [4,5,6]

coleccion3 = coleccion1 + coleccion2
print(coleccion3)

coleccion1.extend(coleccion2)
print(coleccion1)