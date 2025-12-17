def solicitar_codigo():
    codigo = input("ingrese su codigo de identificacion ")
    return codigo
def aprobar_codigo(codigo, codigo_especial):
    if codigo == codigo_especial:
        return True
    else:
        return False
def procesar_accesos():
    codigo_especial = "1403"
    permitidos = 0
    denegados = 0
    while True:
        cod = solicitar_codigo()
        if cod == "salir":
            break
        if aprobar_codigo(cod, codigo_especial):
            print("accceso permitido")
            permitidos = permitidos + 1
        else:
            print("Acceso denegado.")
            denegados = denegados + 1
    return permitidos, denegados
def mostrar_resultados(permitidos, denegados):
    print("acceso permitido", permitidos)
    print("Acceso denegado", denegados)





# PROGRAMA PRINCIPAL
codigo=solicitar_codigo()
permitidos, denegados = procesar_accesos()
mostrar_resultados(permitidos, denegados)
