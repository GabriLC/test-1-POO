from modelo.turno import Turno


class CajaAtencion:

    def __init__(self):
        self.__cola_turnos = []
        self.__contador = 1

    def agregar_persona(self, persona):
        turno = Turno(self.__contador, persona)
        self.__cola_turnos.append(turno)

        print(f"Se agregó: {turno}")

        self.__contador += 1

    def atender_siguiente(self):

        if self.esta_vacia():
            print("No hay personas en espera")
            return None

        turno = self.__cola_turnos.pop(0)

        print(f"Atendiendo: {turno}")

        return turno

    def esta_vacia(self):
        return len(self.__cola_turnos) == 0

    def proximo_turno(self):

        if self.esta_vacia():
            print("No hay turnos pendientes")
            return None

        return self.__cola_turnos[0]