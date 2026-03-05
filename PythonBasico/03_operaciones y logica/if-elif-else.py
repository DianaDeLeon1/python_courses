x = 5
y = 3 
z = 10

if x > y or x > z:
    print("x es mayor a o y x es mayor a z")
elif y > x:
    print("y es mayor a x")
elif x == y:
    print("x es igual a y")
else:
    print("Ninguna de las condiciones anteriores se cumplió")

a = "Python" 
b = "JavaScript"
c = "Python"

if a == c:
    if a ==b:
        print("A es igual a C, pero es distito a B")
    else: 
        print("Estoy saliendo por el else del if interno")
else:
    print("A no es igual a C")

e = 10 
f = 10

if e == f : #No se que hacer si estas dos variables osn iguales 
    pass #PAra ignorar la estructura if, hasta definir que comportamiento se espera 