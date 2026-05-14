import time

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

printc(BLUE, "Leyendo datos en tiempo real..\n")

try:
    while True:
        rpm = conexion.query(obd.commands.RPM)
        velocidad = conexion.query(obd.commands.SPEED)
        temperatura = conexion.query(obd.commands.COOLANT_TEMP)
        carga_motor = conexion.query(obd.commands.ENGINE_LOAD)
        voltaje = conexion.query(obd.commands.CONTROL_MODULE_VOLTAGE)

        printc(CYAN, "=== Datos OBD en tiempo real ===")

        if not rpm.is_null():
            printc(CYAN, f"RPM {rpm.value}")

        if not velocidad.is_null():
            printc(CYAN, f"Velocidad {velocidad.value}")

        time.sleep(1)

except Exception as e:
        printc(BLUE,"\nPROGRAMA FINALIZADO")
finally:
    conexion.close()