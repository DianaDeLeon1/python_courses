ORDER_FILE = "orders.txt" #Constante, por eso está en mayusculas

def order_coffe():
    print("\n Elige el café que quieras")
    print("1. Espresso")
    print("2. Americano")
    print("3. Capuccino")
    print("4. Latte")
    print("5. Cortado")
   

    option = int(input("Opción: "))

    coffes = {
        1 : "Espresso",
        2 : "Americano",
        3 : "Capuccino",
        4 : "Latte",
        5 : "Cortado"        
    }

    if option in coffes:
        chosen_coffe = coffes[option]
        print("Has pedido un " + chosen_coffe + ".\n---¡Preparando café!---")

        with open(ORDER_FILE, "a") as file:
            file.write(chosen_coffe + "\n")
    else:
        print("La opción no es valida, por favor intenta de nuevo")