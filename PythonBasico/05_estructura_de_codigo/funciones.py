#Funcion: es un bloque de código que solo se ejecuta cuando la llamamos. Permiten organizar y modulizar el ódigo (reutiliable)

def saludar(nombre, nacionalidad = "México" ): #Argumentos
    print("Hola,", nombre, "de", nacionalidad)

"""saludar("Pedro", "Colombia") #Parametros
saludar("Diana", "México")
saludar("David")"""

def sumar(a,b):
    return a + b

resultado = sumar(2,3)
print(resultado)

def funcion():
    pass

def resta (c,d):
    return(c-d)
resResta = resta(5,1)
print(resResta)

def multiplicar (e,f):
    return e*f
restMult = multiplicar(2,2)
print(restMult)

def division (g,h):
    return(g/h)
resDiv = division(4,2)
print(resDiv)