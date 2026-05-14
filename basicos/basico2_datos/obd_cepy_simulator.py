'''
Simulador de OBD
I.E.S. Castelar
Cuuso de Espacialización Desarrollo de Aplicaciones en Lenguajes Python - CEPY
2025-2026
'''

import random


class OBDResponse:
    """Clase que envuelve la respuesta de un comando OBD"""

    def __init__(self, value):
        # Valor devuelto por el sensor (RPM, velocidad, errores, etc.)
        self.value = value

    def is_null(self):
        # Comprueba si la respuesta no contiene datos
        return self.value is None


class OBDCommand:
    """Representa un comando OBD (RPM, SPEED, etc.)"""

    def __init__(self, name):
        # Nombre interno del comando
        self.name = name


class commands:
    """Lista de comandos disponibles (simula obd.commands)"""

    GET_DTC = OBDCommand("GET_DTC")  # Obtener errores del vehículo
    CLEAR_DTC = OBDCommand("CLEAR_DTC")  # Borrar errores
    RPM = OBDCommand("RPM")  # Revoluciones por minuto
    SPEED = OBDCommand("SPEED")  # Velocidad del vehículo
    COOLANT_TEMP = OBDCommand("COOLANT_TEMP")  # Temperatura motor
    ENGINE_LOAD = OBDCommand("ENGINE_LOAD")  # Carga del motor
    CONTROL_MODULE_VOLTAGE = OBDCommand("CONTROL_MODULE_VOLTAGE")  # Voltaje ECU


class OBDCepySimulator:
    """Simulador de un sistema OBD real"""

    # Diccionario de errores OBD simulados
    ERRORS = {
        "P0300": "Fallos de encendido aleatorios",
        "P0171": "Mezcla pobre",
        "P0420": "Catalizador ineficiente",
        "P0101": "Error sensor MAF",
        "P0113": "Temperatura de admisión alta",
        "P0128": "Temperatura del motor incorrecta",
        "P0455": "Fuga grande EVAP",
        "P0500": "Sensor de velocidad",
        "U0100": "Sin comunicación con ECU",
        "C0035": "Sensor ABS rueda izquierda",
        "B0020": "Problema airbag",
    }

    # Límite máximo de velocidad simulada
    SPEED_MAX = 300

    def __init__(self, portstr=None, baudrate=None, protocol=None, fast=True,
                 timeout=0.1, check_voltage=True, start_low_power=False):

        # Lista de errores activos en el sistema
        self.active_errors = []

        # Genera errores aleatorios al iniciar
        self.generate_errors()

        # Estado del vehículo simulado
        self.speed = 0
        self.orientation = 1  # dirección (acelera o desacelera)
        self.type = 0

    def generate_errors(self, amount=3):
        """Genera errores aleatorios al iniciar el simulador"""

        self.active_errors = random.sample(
            list(self.ERRORS.keys()),  # códigos de error disponibles
            k=min(amount, len(self.ERRORS))  # evita pedir más de los disponibles
        )

    def close(self):
        """Cierra la conexión (simulada)"""
        pass

    def status(self):
        """Estado del simulador"""
        return "OBD Connected"

    def is_connected(self):
        """Simula que siempre está conectado"""
        return True

    def query(self, cmd, force=False):
        """Ejecuta un comando OBD y devuelve una respuesta simulada"""

        # Permite usar cmd.name o string directamente
        name = cmd.name if hasattr(cmd, "name") else cmd

        # =========================
        # CÓDIGOS DE ERROR (DTC)
        # =========================
        if name == "GET_DTC":
            return OBDResponse(
                [(code, self.ERRORS[code]) for code in self.active_errors]
            )

        # Borrar errores
        elif name == "CLEAR_DTC":
            self.active_errors.clear()
            return OBDResponse(True)

        # RPM del motor
        elif name == "RPM":
            return OBDResponse(random.randint(800, 5000))

        # Velocidad del vehículo
        elif name == "SPEED":

            # Cambia dirección aleatoriamente
            v = random.randint(0, 10)
            if v == 0:
                self.orientation *= -1

            # Actualiza velocidad
            self.speed += random.randint(1, 5) * self.orientation

            # Limita entre 0 y SPEED_MAX
            self.speed = max(0, min(self.speed, self.SPEED_MAX))

            return OBDResponse(self.speed)

        # Temperatura del motor
        elif name == "COOLANT_TEMP":
            return OBDResponse(random.randint(20, 90))

        # Carga del motor (%)
        elif name == "ENGINE_LOAD":
            return OBDResponse(random.randint(10, 90))

        # Voltaje de la ECU
        elif name == "CONTROL_MODULE_VOLTAGE":
            return OBDResponse(round(random.uniform(11.5, 14.5), 2))

        # Si el comando no existe
        return OBDResponse(None)

    def get_errors(self):
        """Devuelve errores activos con su descripción"""
        return {code: self.ERRORS[code] for code in self.active_errors}

    def clear_errors(self):
        """Borra todos los errores activos"""
        self.active_errors.clear()

    def add_error(self, code):
        """Añade un error manualmente"""
        if code in self.ERRORS and code not in self.active_errors:
            self.active_errors.append(code)

    def remove_error(self, code):
        """Elimina un error específico"""
        if code in self.active_errors:
            self.active_errors.remove(code)