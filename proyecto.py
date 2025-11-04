import os

ARCHIVO_PRODUCTOS = "productos.txt"

'''
def leer_productos():
    productos = []
    if os.path.exists(ARCHIVO_PRODUCTOS):
        with open(ARCHIVO_PRODUCTOS, "r", encoding="utf-8") as archivo:
            for linea in archivo.readlines():
                if linea:
                    
                    if not linea or linea.startswith("ID#"): continue
                    if not linea or linea.startswith("AUTO_INCREMENT"): continue
                    _id,nombre,precio,stock = linea.split("#")
                    productos.append({
                        "id": int(_id),
                        "nombre": nombre,
                        "precio": float(precio),
                        "stock": int(stock)
                    })
    return productos
'''

def leer_productos():
    productos = []
    if os.path.exists(ARCHIVO_PRODUCTOS):
        with open(ARCHIVO_PRODUCTOS, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            for linea in lineas[1:-1]:
                if linea:
                    _id,nombre,precio,stock = linea.split("#")
                    productos.append({
                        "id": int(_id),
                        "nombre": nombre,
                        "precio": float(precio),
                        "stock": int(stock)
                    })
    return productos

def recuperar_autoincrement():
    if os.path.exists(ARCHIVO_PRODUCTOS):
        with open(ARCHIVO_PRODUCTOS, "r", encoding="utf_8") as archivo:
            lineas = archivo.readlines()[-1].split("=")[1]
            return int(lineas)
        
def validar_archivo():
    if os.path.exists(ARCHIVO_PRODUCTOS):
        return True
    
def crear_archivo():
    with open(ARCHIVO_PRODUCTOS, "w", encoding="utf-8") as archivo:
        archivo.write("ID#Nombre#Precio#Stock \n")
        archivo.write("AUTO_INCREMENT=2 \n")



def guardar_productos(productos, auto_increment):
    with open(ARCHIVO_PRODUCTOS, "w", encoding= "utf-8") as archivo:
        archivo.write("ID#Nombre#Precio#Stock \n")
        for p in productos:
            archivo.write(f"{p["id"]}#{p["nombre"]}#{p["precio"]}#{p["stock"]}\n")
        archivo.write(f"AUTO_INCREMENT={auto_increment}")

def mostrar_productos():
    pass
                

def agregar_producto():
    productos = leer_productos()
    auto_increment = recuperar_autoincrement()
    nombre = input("nombre del producto: ")
    precio = float(input("precio: "))
    stock = int(input("stock: "))
    auto_increment +=1
    productos.append({
        "id": int(auto_increment),
        "nombre": nombre,
        "precio": float(precio),
        "stock": int(stock)
    })
    guardar_productos(productos, auto_increment)
    print("producto agregado con exito")
    

def vender_producto():
    productos = leer_productos()
    auto_increment = recuperar_autoincrement()
    if not productos:
        print("no hay productos para vender")
        return 
    id_ = int(input("ingrese el id del producto a vender: "))
    cantidad = int(input("ingrese la cantidad: "))
    
    for p in productos:
        if p["id"] == id_:
            if p["stock"] >= cantidad:
                p["stock"] -= cantidad
                print(f"venta realizada de {cantidad} unidades del producto {p["nombre"]}")
                break
            else:
                pint("no hay productos suficientes")
        else:
            print("no hay producto")
    guardar_productos(productos, auto_increment)
vender_producto()

def menu():
    while True:
        print("TIENDA DEV SENIOR")
        print("1. mostrar productos")
        break
        
        
'''if __name__ == "__main__":
    if validar_archivo():
        menu()
    else:
        crear_archivo()
        print("se creo el archivo")
        menu()'''