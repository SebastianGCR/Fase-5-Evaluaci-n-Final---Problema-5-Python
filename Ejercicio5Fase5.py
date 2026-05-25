"""
Sebastián Garavito Camacho
Grupo: 213022_938
Programa: Una matriz registra las horas trabajadas por un equipo durante la semana: [Nombre del Recurso, Lunes, Martes, ..., Viernes]. Necesitas calcular el total de horas semanales por persona y señalar si alguien excedió las horas estándar. 
Código Fuente: autoría propia

"""

#Se declaran las variables
matrizResultadosFinales=[]
clasificacion: int=0 
#Funcion para imprimir el día de la semana a partir del número ingresado, se utiliza para mejorar la legibilidad del código. Se utiliza un match case para evitar múltiples if anidados.
def dia(int):
    match int:
        case 1:
            return "lunes"
        case 2:
            return "martes"
        case 3:
            return "miércoles"
        case 4:
            return "jueves"
        case 5:
            return "viernes"
#Función para calcular las horas totales semanales por persona y clasificar si excedió las horas estándar o no. Devuelve una matriz con el nombre del trabajador, las horas totales y la clasificación.
def horasSemanales(matriz):
    matrizResultados=[]
    for i in range(len(matriz)):
        matrizTemporal=["",0,""]
        horasTotales=0
        for j in range(1,6):
            horasTotales+=matriz[i][j]
        matrizTemporal[0]=matriz[i][0]
        matrizTemporal[1]=horasTotales
        if horasTotales>40:
            matrizTemporal[2]="Sobretiempo"
        else:
            matrizTemporal[2]="Horario estándar"
        matrizResultados.append(matrizTemporal)
    return matrizResultados
#Proceso principal del programa, se utiliza un while true para permitir al usuario repetir el proceso si así lo desea. Se ingresan los datos de los empleados y sus horas trabajadas, se calculan las horas totales y se imprime el resultado final.
while True:
    matrizTrabajadores=[]
    numEmpleados: int=0
    while True:
        try:
            numEmpleados= int(input("Por favor ingrese el número de empleados:"))
            if numEmpleados>0: break
            print("Número de empleados debe ser mayor a 0, intente de nuevo.")
        except ValueError:
            print("Opcion invalida, intente de nuevo.")
    for i in range(numEmpleados):
        matrizHoras=["",0,0,0,0,0]
        matrizHoras[0]=input("Por favor ingrese el nombre del empleado "+str(i+1)+":")
        for j in range(1,6):
            while True:
                try:
                    matrizHoras[j]= int(input("Por favor ingrese las horas trabajadas el día "+dia(j)+":"))
                    if 1 <= matrizHoras[j] <= 24: break
                    print("Número de horas debe ser mayor o igual a 1 y menor o igual a 24, intente de nuevo.")
                except ValueError:
                    print("Opcion invalida, intente de nuevo.")
        matrizTrabajadores.append(matrizHoras)
    matrizResultadosFinales=horasSemanales(matrizTrabajadores)
    print("")
    print("Resultados finales:")
    print("Nombre", "\tHoras Totales", "\tClasificación")
    for i in range(len(matrizResultadosFinales)):
        print(matrizResultadosFinales[i][0], "\t", matrizResultadosFinales[i][1], "\t\t", matrizResultadosFinales[i][2])
    while True:
        try:
         seleccion=int(input("¿Desea hacer el proceso de nuevo? ingrese cualquier numero para ¨Si¨ ó ¨2¨ para salir del programa: "))
         break
        except ValueError:
            print("Opcion invalida, intente de nuevo.")
    #Salida del sistema por elección del usuario
    if seleccion==2:
        print("Gracias por usar el sistema de clasificación de horas trabajadas")
        break

