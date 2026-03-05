v = True
f = False

print(v)
print(f)

print(5 > 3) #Verdadero
print(3 > 5) #Falso

print(type(v))

print(bool("Hola mundo")) #True, tiene contenido
print(bool("")) #False, no tiene contenido 

#True
print(bool("abc"))
print(bool(123))
print(bool(["manzana", "Pera"]))

#False
print(bool(""))
print(bool(0))
print(bool([]))
print(bool(None))

x = 123
print(isinstance(x, int)) #True

y = 123.5
print(isinstance(y, int)) #False