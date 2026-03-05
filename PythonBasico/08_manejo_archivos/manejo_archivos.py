#open(nombre, modo)

#R (read)
#W (write) 
#X (Crear archivo nuevo)
#Abrir y cerrar el archivo de manera manual
    #f = open("archivo.txt", "r")
    #print(f.readline())
    #f.close()

try:
    #Abrir y cerrar el archivo de manera automática
    with open("archivo.txt", "r") as f:
        print(f.readline())
        print(f.readline())
except FileNotFoundError:
    open("archivo.txt", "x")
    print("No se a encontrado el archivo")
try:
    with open("archivo.txt", "a") as f: #Append, escribe al final de la última línea
        f.write("\n")
        f.write("Hola mundo, desde el write desde el with")
    with open("archivo.txt", "r") as f:
        print(f.read()) #Lee todo el archivo
except FileNotFoundError:
    print("No se a encontrado el archivo")


"""try:
    with open("archivo.txt", "w") as f: #Sobre escribe
        f.write("Hola mundo, desde el write desde el with")
    with open("archivo.txt", "r") as f:
        print(f.readline()) #Lee una lìnea
except FileNotFoundError:
    print("No se a encontrado el archivo")"""