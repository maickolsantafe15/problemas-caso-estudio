def pedir_tipo():
 tipo = input("Tipo D deposito R retiro o FIN: ")
 return tipo
def solicitar_monto():
    monto = float(input("monto "))
    return monto
def procesar_transaccion():
    saldo = 1000
    trans = 0
    tipo = pedir_tipo()
    while tipo != "FIN":
        if tipo == "D":
            m = solicitar_monto()
            saldo = saldo + m
            trans = trans + 1
        else:
            if tipo == "R":
                m = solicitar_monto()
                if saldo - m >= 0:
                    saldo = saldo - m
                    trans = trans + 1
                else:
                    print("no se puede retirar, saldo insuficiente")
            else:
                print("tipo no valido")

        tipo = pedir_tipo()
    return saldo, trans
def mostrar_resultado(saldo, trans):
    print("saldo final:", saldo)
    print("transacciones validas:", trans)

# PROGRAMA PRINCIPAL
saldo, trans = procesar_transaccion()
mostrar_resultado(saldo, trans)
