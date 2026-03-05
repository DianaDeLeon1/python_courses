from menu import show_menu
from orders import order_coffe
from log import order_logs

def main():
    while True:
        show_menu()
        option = int(input("Selecciona una opción: "))

        if option == 1: 
            order_coffe() 
        elif option == 2:
            order_logs()
        elif option == 3:
            print("\n Muchas gracias probar nuestros riquísimos cafes")
            break
        else:
            print("Opicón invalida, por favor, seleccione una de las opciones sugeridas")

if __name__ == "__main__":
    main()