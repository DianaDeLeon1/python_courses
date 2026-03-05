palabra= "Python"

for letra in palabra:
    print(letra)


#Reto

adjetivos = ["Rica", "Saludable"]
frutas = ["Manzana", "Naranja", "Pera"]

for fruta in frutas:
    for adjetvo in adjetivos:
        print("La ", fruta, "es ", adjetvo)


"""for adjetivo in adjetivos:
    for fruta in frutas:
        print("La ", fruta, "es", adjetivo)"""

"""for fruta in frutas:
    if fruta == "Naranja": 
        #break
        continue
    print(fruta)
else: 
    print("Ya terminamos el bucle for")

print("_____________________")"""
#Range
#Comienza desde el 0 y termina en el nùmero que asignamos sin incluirlo
"""for i in range(10):
    print(i)

for j in range(3,5):
    print(j)

for k in range(0,10,2):
    print(k)"""

for i in range(20):
    pass