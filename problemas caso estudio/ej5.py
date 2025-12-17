def solicitar_precio():
    precio = float(input("precio del producto: "))
    return precio
def solicitar_cantidad():
    cantidad = int(input("cantidad: "))
    return cantidad
def calcular_compra(precio,cantidad):
    subtotal = 0
    seguir = input("agregar producto (si/no): ")
    while seguir != "no":
        precio = solicitar_precio()
        cantidad = solicitar_cantidad()
        subtotal = subtotal + (precio * cantidad)
        seguir = input("agregar otro producto (si/no): ")
    return subtotal
def calcular_descuento(subtotal):
    if subtotal > 1000:
        descuento = subtotal * 0.10
    else:
        if subtotal > 500:
            descuento = subtotal * 0.05
        else:
            descuento = 0
    total = subtotal - descuento
    return total, descuento
def mostrar_resultado(total, descuento):
    print("descuento dado:", descuento)
    print("monto final a pagar:", total)

#  programa principal
precio=solicitar_precio()
cantidad=solicitar_cantidad()
subtotal = calcular_compra(precio,cantidad)
total, descuento = calcular_descuento(subtotal)
mostrar_resultado(total, descuento)
