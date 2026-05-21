class Persona:

    def __init__(self, nombre, documento):
        self.__nombre = nombre
        self.__documento = documento

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def documento(self):
        return self.__documento

    @documento.setter
    def documento(self, documento):
        self.__documento = documento

    def __str__(self):
        return f"{self.__nombre} - {self.__documento}"