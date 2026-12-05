from Persona import Persona


class Jugador(Persona):
    def __init__(self, nombre:str, simbolo:str):
        super().__init__(nombre)
        self.__simbolo = "X"
        self.__victorias = 0
        self.set_simbolo(simbolo)

    def get_simbolo(self)->str:
        return self.__simbolo

    def set_simbolo(self, simbolo: str):
        simbolo_limpio = simbolo.strip().upper()
        if simbolo_limpio in ("X", "O"):
            self.__simbolo = simbolo_limpio

    def get_victorias(self)->int:
        return self.__victorias

    def sumar_victoria(self):
        self.__victorias += 1

    def __str__(self)->str:
        return (
            f"{super().__str__()} | Símbolo: {self.__simbolo} "
            f"| Victorias: {self.__victorias}"
        )
