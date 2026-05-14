import obd_cepy_simulator as obd

from colores_ansi import *

try:
    conexion = obd.OBDCepySimulator()
    #conexion = obd.OBD("CDM7")

    if conexion.is_connected():
        printc(RED,"Conexion establecida ")
    else:
        printc(RED,"No se pudo realizar la conexion")
        exit()
except Exception as e:
    printc(RED,"Se ha producido un error al realizar la conexion")
    exit()

respuesta = conexion.query(obd.commands.GET_DTC)

if respuesta.value:
    printc(BLUE,"Errores detectados. \n")

    for codigo, descripcion in respuesta.value:
        printc(CYAN,f"{codigo} -> {descripcion}")
else:
    print(CYAN,"No hay errores")