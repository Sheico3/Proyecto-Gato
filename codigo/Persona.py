class Persona():
    def __init__(self, nombre):
        self.__nombre = ""
        self.set_nombre(nombre)

    def get_nombre(self)->str:
        return self.__nombre

    def set_nombre(self, nombre: str):
        limpio = " ".join(nombre.strip().split())
        if 1 <= len(limpio) <= 30:
            self.__nombre = limpio.title()
        else:
            self.__nombre = "Jugador"

    def __str__(self) -> str:
        return f"Nombre: {self.__nombre}"
        
