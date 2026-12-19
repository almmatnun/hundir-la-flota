"""Punto de entrada y bucle principal de Hundir la Flota."""

from tablero import Tablero
from funciones import (
    mostrar_instrucciones,
    pedir_coordenadas,
    disparo_aleatorio_maquina,
    realizar_disparo,
    quedan_barcos,
    barcos_restantes,
)

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None


def decir_frase(texto, indice_voz=0, velocidad=175):
    """Lee un texto en voz alta con la voz elegida y un ritmo más natural."""
    if pyttsx3 is None:
        return
    try:
        motor = pyttsx3.init()
        voces = motor.getProperty("voices")
        if voces and 0 <= indice_voz < len(voces):
            motor.setProperty("voice", voces[indice_voz].id)
        motor.setProperty("rate", velocidad)
        motor.say(texto)
        motor.runAndWait()
        motor.stop()
    except Exception:
        pass


def jugar_una_partida():
    print("¡Bienvenidos a Hundir la Flota!")
    decir_frase("¡Hola qué tal! Qué alegría tenerte por aquí, ¡Bienvenidos a Hundir la Flota!")
    mostrar_instrucciones()

    # 1. Preparación inicial
    nombre_jugador = input("Introduce tu nombre: ").strip() or "Jugador"
    decir_frase(f"¡Vamos allá {nombre_jugador}! ¿Estás listo para comenzar? ¡A jugar!")

    tablero_jugador = Tablero(nombre_jugador)
    tablero_maquina = Tablero("Máquina")

    tablero_jugador.colocar_barcos_aleatorio()
    tablero_maquina.colocar_barcos_aleatorio()

    print("\nTu tablero:")
    tablero_jugador.mostrar()

    # 2. Bucle principal de la partida
    while True:
        # Turno del jugador
        while True:
            print(f"\nTablero de {nombre_jugador}:")
            tablero_jugador.mostrar()

            print("\nTablero rival:")
            tablero_maquina.mostrar(ocultar_barcos=True)

            restantes = barcos_restantes(tablero_maquina)
            if restantes is not None:
                print(f"Barcos rivales restantes: {restantes}")

            print(f"\nTurno de {nombre_jugador}:")
            fila, columna = pedir_coordenadas()
            resultado = realizar_disparo(tablero_maquina, fila, columna, es_maquina=False)

            if resultado == "ya_disparado":
                decir_frase("Ya disparaste a esa casilla, elige otra coordenada.")
                continue

            if resultado == "repetir":
                decir_frase("¡Boom! ¡Directo al blanco! ¡Barco tocado! Repites turno.")
                if not quedan_barcos(tablero_maquina):
                    print(f"\n¡Felicidades {nombre_jugador}! Has hundido toda la flota rival. ¡Has ganado!")
                    decir_frase(f"¡Felicidades {nombre_jugador}, has ganado la partida!")
                    return
            else:  # "pasar"
                decir_frase("¡Nada de nada! Solo agua por esta zona.")
                break
                tablero_maquina.mostrar(ocultar_barcos=True)
                break

        # Turno de la máquina
        while True:
            print("\nTurno de la Máquina:")
            fila_m, col_m = disparo_aleatorio_maquina(tablero_jugador)
            print(f"La Máquina dispara a ({fila_m}, {col_m}):")
            resultado_m = realizar_disparo(tablero_jugador, fila_m, col_m, es_maquina=True)

            print("\nTu tablero:")
            tablero_jugador.mostrar()

            if resultado_m == "repetir":
                decir_frase("¡La máquina te ha tocado un barco! Mala suerte, repite turno.")
                if not quedan_barcos(tablero_jugador):
                    print("\nLa Máquina ha hundido todos tus barcos. ¡Has perdido!")
                    decir_frase("Game over, has perdido. ¡Gua, gua, quaaaa!")
                    return
            else:  # "pasar"
                decir_frase("¡La máquina ha fallado, solo agua!")
                break


def iniciar_partida():
    while True:
        jugar_una_partida()

        while True:
            respuesta = input("\n¿Quieres volver a jugar? ('s'/'n'): ").strip().lower()
            if respuesta == "s":
                print("\n¡Reiniciando partida...! Cargando nuevos tableros...\n")
                decir_frase("¡Reiniciando partida! Cargando nuevos tableros.")
                break
            elif respuesta == "n":
                print("¡Gracias por jugar! Hasta la próxima.")
                decir_frase("¡Gracias por jugar! Hasta la próxima.")
                return
            else:
                print("Por favor, introduce 's' para sí o 'n' para no.")
                decir_frase("Por favor, introduce 's' para sí o 'n' para no.")


if __name__ == "__main__":
    iniciar_partida()
