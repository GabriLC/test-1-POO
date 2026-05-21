class Turno:

    def __init__(self, numero, persona):
        self.__numero = numero
        self.__persona = persona

    @property
    def numero(self):
        return self.__numero

    @property
    def persona(self):
        return self.__persona

    def __str__(self):
        return f"Turno {self.__numero} -> {self.__persona.nombre}"