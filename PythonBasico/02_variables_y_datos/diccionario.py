#Coleccion de pares clave valor (Ordenado a partir de python 3.7)

auto = {
    "marca": "reanault",
    "modelo": "clio",
    "año": 2025
}

print(auto)
print(auto["marca"])
print(auto.get("marca"))
print(auto.keys())
print(auto.values())

if "marca" in auto: 
    print("Marca es una de las propiedades de este diccionario")

auto["año"] = 2020

print(auto["año"])
print(auto)

auto["color"] = "verde"
print(auto)

auto.update({"año":2022, "puertas":4})
print(auto)

"""auto.pop("puertas")
print(auto)

auto.popitem()
print(auto)

auto.clear()
print(auto)"""

for k in auto: #Keys
    print(k) 

print("____________")

for v in auto.values(): #Values
    print(v)

print("____________")

for k,v in auto.items():
    print(k,v)

print("____________")

#Diccionarios anidados 

familia = {
    "hijo1" : {
        "nombre" : "Pedro",
        "edad" : 8
    },
    "hijo2" : {
        "nombre" : "Ana",
        "edad" : 7
    },
    "hijo3" : {
        "nombre" : "Marcelo",
        "edad" : 6
    }
}

print(familia["hijo1"]["nombre"])