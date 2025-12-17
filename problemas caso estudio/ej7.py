def solicitar_venta():
    ventas = float(input("monto de venta del vendedor "))
    return ventas
def encartar_ventas(ventas):
    meta = 5000
    cumplidos = 0
    total = 0
    venta = solicitar_venta()
    while venta > 0:
        total = total + 1
        if venta >= meta:
            cumplidos = cumplidos + 1
            print("meta cumplida, FELICITACIONES")
        venta = solicitar_venta()
    return cumplidos, total
def imprimir_resultado(cumplidos, total):
    print("vendedores con meta cumplida", cumplidos)
    print("total de vendedores procesados", total)

# programa principal
ventas=solicitar_venta()
cummplidos, total = encartar_ventas(ventas)
imprimir_resultado(cummplidos, total)
