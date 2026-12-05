import random
from juegoDELgato import JuegoDelGato


class GatoBot(JuegoDelGato):
    def jugada(self, valor):
        if valor.upper() == "O":
            libres = [i for i, c in enumerate(self.tablero) if c == "-"]
            if libres:
                pos = random.choice(libres)
                self.tablero[pos] = valor
                print(f"Bot ({valor}) eligió la posición {pos + 1}")
                self.tableroVer()
        else:
            super().jugada(valor)
