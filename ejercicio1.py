#solicitamos el nobre del cliente
cliente = input("Cliente: ")

#validamos con while que sean letras
while not (cliente.isalpha()):
    cliente = input("ERROR, por favor, ingrese el nombre del cliente (solo letras): ")

#solicitiamos la cantidad de productos a comprar
cant_productos = (input("Cantidad de productos: "))

#validamos que sea un numero positivo
while not (cant_productos.isdigit()) or cant_productos == "0":
    cant_productos = (input("ERROR, por favor, ingrese la cantidad de productos (solo numeros): "))

#transformamos el string en un entero
cant_productos = int(cant_productos)

#generamos una variable para sumar el total
precio_total_sin_desc = 0
#generamos una variable para sumar el precio total con descuentos
precio_total_con_desc = 0
#generamos una variable para almacenar la lista de productos
lista = ""

#generamos un bucle con la cantidad de productos
for c in range (cant_productos):
    #solicitamos el ingreso del precio
    precio = input(f"Producto {c+1} - precio: ")
    while not (precio.isdigit()):
        precio = input(f"ERROR, por favor, ingrese el precio del producto {c+1}: ")
    #transformamos el precio en un entero
    precio = int(precio)
    #consultamos si tiene descuento
    descuento = input("Descuento (S/N): ").lower()
    #descuento = input("El producto tiene descuento (S/N)?: ").lower()
    while not (descuento == "s" or descuento == "n"):
        descuento = input("ERROR, solo use S o N para confirmar descuento: ").lower()
    #sumamos el precio total del producto
    precio_total_sin_desc += precio
    #creamos una lista donde almacenamos los datos de los productos
    lista += f"Producto {c+1} - Precio: {precio} Descuento (S/N): {descuento}\n"
    #calculamos y sumamos descuentos
    if descuento == "s":
        precio *= 0.9
        precio_total_con_desc += precio
    elif descuento == "n":
        precio_total_con_desc += precio

#imprimimos los valores 
print(f"""\nCliente: {cliente}
Cantidad de productos: {cant_productos}
{lista}
Total sin descuento: ${precio_total_sin_desc}
Total con descuentos: ${precio_total_con_desc:.2f}
Ahorro: ${(precio_total_sin_desc-precio_total_con_desc):.2f}
Promedio por producto: ${(precio_total_con_desc/cant_productos):.2f}""" )