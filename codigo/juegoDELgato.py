class JuegoDelGato:
    def __init__(self):
        self.tablero = [
            "-", "-", "-",
            "-", "-", "-",
            "-", "-", "-",
        ]
        self.ganador = None

    def reiniciar(self):
        self.tablero = [
            "-", "-", "-",
            "-", "-", "-",
            "-", "-", "-",
        ]
        self.ganador = None
    global tablero, ganardor
    tablero=["-","-","-",
             "-","-","-",
             "-","-","-",]
    ganador= None
                    
                        
    def HuboGanador(self):
        self.controlLinea()
        self.controlVertical()
        self.controlDiagonal()

    def controlLinea(self):
        if self.tablero[0] == self.tablero[1] == self.tablero[2] != "-":
            self.ganador = self.tablero[0]
        elif self.tablero[3] == self.tablero[4] == self.tablero[5] != "-":
            self.ganador = self.tablero[3]
        elif self.tablero[6] == self.tablero[7] == self.tablero[8] != "-":
            self.ganador = self.tablero[6]

    def controlVertical(self):
        if self.tablero[0] == self.tablero[3] == self.tablero[6] != "-":
            self.ganador = self.tablero[0]
        elif self.tablero[1] == self.tablero[4] == self.tablero[7] != "-":
            self.ganador = self.tablero[1]
        elif self.tablero[2] == self.tablero[5] == self.tablero[8] != "-":
            self.ganador = self.tablero[2]

    def controlDiagonal(self):
        if self.tablero[0] == self.tablero[4] == self.tablero[8] != "-":
            self.ganador = self.tablero[0]
        elif self.tablero[2] == self.tablero[4] == self.tablero[6] != "-":
            self.ganador = self.tablero[2]

    def jugada(self, valor):
        anoto = False
        while anoto == False:
            posicion = int(input("elige una posicion del 1 al 9:  "))
            posicion -= 1
            if posicion < 0 or posicion > 8:
                print("posicion invalida")
            elif self.tablero[posicion] == "-":
                anoto = True
            else:
                print("posicion ya ocupada tonto")
        self.tablero[posicion] = valor
        self.tableroVer()

    def tableroVer(self):
        print("\n")
        print(self.tablero[0] + "|" + self.tablero[1] + "|" + self.tablero[2] + "   1| 2 |3")
        print(self.tablero[3] + "|" + self.tablero[4] + "|" + self.tablero[5] + "   4| 5 |6")
        print(self.tablero[6] + "|" + self.tablero[7] + "|" + self.tablero[8] + "   7| 8 |9")
        print("\n")
