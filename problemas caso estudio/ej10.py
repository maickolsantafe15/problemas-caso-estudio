#"""""""zona funcion"""
def pedir_horas():
    horas = int(input("Horas extra trabajadas: "))
    return horas
def procesar_bonificacion():
    total = 0
    emp = 0
    horas = pedir_horas()
    while horas >= 0:
        if horas > 5:
            bono = horas * 15
            total = total + bono
            emp = emp + 1
        else:
            if horas > 0:
                bono = horas * 10
                total = total + bono
                emp = emp + 1
        horas = pedir_horas()
    return total, emp
def mostrar(total, emp):
    print("Bonificacion total:", total)
    print("Empleados con bonificacion:", emp)
# PROGRAMA PRINCIPAL
horas=pedir_horas()
total, emp = procesar_bonificacion()
mostrar(total, emp)
