#Sets (conjuntos), coleccion no ordenada de elemenot únicos (no se puede acceder por índices)

frutas = {"Manzana", "Naranja", "Mandarina", "Naranja"} 
print(frutas) #Elemento duplicado va a ser ignorado
print(type(frutas))
print(len(frutas)) #El elemento duplicado va a ser ignorado

print("Manzana" in frutas)
print("Pera" not in frutas)

#Agregar elementos 
#Add
frutas.add("Pera")
print(frutas)

#Update
frutasTropicales = {"Piña", "Mango"}
frutas.update(frutasTropicales) #Agregar en list, tuples y sets
print(frutas)


#Eliminar elementos
#Remove
frutas.remove("Mango")
print(frutas)

#Discard
frutas.discard("Pera")
print(frutas)

#Pop (elimina elemento aleatorio)
frutas.pop()
print(frutas)

#Clear (vaciar el set)
frutas.clear()
print(frutas)


"""conjutos = {"Python", 5, False}
print(conjutos)
print(type(conjutos))

for item in conjutos:
    print(item)"""


print("------- OPERACIONES ENTRE SETS -------")

a = {"a", "b", "c"}
b = {"c", "d", "e"}

c = a.union(b) #Todos los elementos sin repetidos
print(c)

i = a.intersection(b) #Elementos que tengan en común
print(i)

d = a.difference(b) #Elementos que esté en a, pero no en b
print(d)