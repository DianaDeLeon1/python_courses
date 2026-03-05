ORDER_FILE = "orders.txt" #Constante

def order_logs():
    try:
        print("\n Historial de pedidos")
        with open(ORDER_FILE, "r") as file:
            orders = file.readlines()
            if orders:
                for i, order in enumerate(orders, start=1): #enumerate nos da un indice y el contenido
                    print(str(i) + ". " + order.strip()) #strip, elimina espacios delante y atrás, también elimina saltos de línea 
            else:
                print("Aún no hay ningún pedido")
    except FileNotFoundError:
        print("\n No existe un historial de pedidos")