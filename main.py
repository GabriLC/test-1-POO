from modelo.persona import Persona
from modelo.caja_atencion import CajaAtencion


def main():

    caja = CajaAtencion()

    persona1 = Persona("Ana Pérez", "2024001")
    persona2 = Persona("Carlos López", "2024002")
    persona3 = Persona("María Torres", "2024003")
    persona4 = Persona("Luis García", "2024004")

    caja.agregar_persona(persona1)
    caja.agregar_persona(persona2)
    caja.agregar_persona(persona3)
    caja.agregar_persona(persona4)

    print("\n--- Atendiendo personas ---")

    caja.atender_siguiente()
    caja.atender_siguiente()

    print("\n--- Próximo turno ---")

    siguiente = caja.proximo_turno()

    if siguiente:
        print(siguiente)

if __name__ == "__main__":
    main()



