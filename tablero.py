import random
import numpy as np


class Tablero:
    def __init__(self, id_jugador, tamano=10):
        self.id_jugador = id_jugador
        self.tamano = tamano
        self.matriz = np.zeros((tamano, tamano), dtype=object)

    def mostrar(self, ocultar_barcos=False):
        """Muestra el tablero actual por pantalla."""
        cabecera = "   " + " ".join(str(i) for i in range(self.tamano))
        print(cabecera)
        print("  +" + "--" * self.tamano + "+")

        for i, fila in enumerate(self.matriz):
            elementos_fila = []
            for celda in fila:
                if celda == "X":
                    elementos_fila.append("💥")
                elif celda in ("A", "~"):
                    elementos_fila.append("💧")
                elif celda == "B":
                    elementos_fila.append("🌊" if ocultar_barcos else "🚢")
                else:
                    elementos_fila.append("🌊")

            print(f"{i} | " + " ".join(elementos_fila) + " |")

        print("  +" + "--" * self.tamano + "+")

    def colocar_barcos_aleatorio(self):
        """Coloca aleatoriamente la flota (20 casillas en total) sin solaparse."""
        # 1 barco de 4, 2 de 3, 3 de 2 y 4 de 1 = 20 casillas de barco
        esloras = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]

        for eslora in esloras:
            colocado = False

            while not colocado:
                orientacion = random.choice(["H", "V"])

                if orientacion == "H":
                    fila = random.randint(0, self.tamano - 1)
                    columna = random.randint(0, self.tamano - eslora)
                    if all(self.matriz[fila][columna + j] == 0 for j in range(eslora)):
                        for j in range(eslora):
                            self.matriz[fila][columna + j] = "B"
                        colocado = True
                else:  # "V"
                    fila = random.randint(0, self.tamano - eslora)
                    columna = random.randint(0, self.tamano - 1)
                    if all(self.matriz[fila + j][columna] == 0 for j in range(eslora)):
                        for j in range(eslora):
                            self.matriz[fila + j][columna] = "B"
                        colocado = True

        print("La flota se ha colocado correctamente.")
