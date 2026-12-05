from Jugadores import Jugador
from juegoDELgato import JuegoDelGato
from GatoBot import GatoBot

def main():
    print("=== JUEGO DEL GATO ===")
    print("1. Dos jugadores")
    print("2. Contra botsito")
    
    modo = input("Elige modo (1 o 2): ").strip()

    nombre1 = input("Nombre jugador 1 (X): ").strip() or "Jugador 1"
    j1 = Jugador(nombre1, "X")

    if modo == "2":
        j2 = Jugador("Bot", "O")
        juego= GatoBot()
        print("modo con bot")
        

    else:
        nombre2 = input("Nombre jugador 2 (O): ").strip() or "Jugador 2"
        j2 = Jugador(nombre2, "O")
        juego = JuegoDelGato()

    while True:
        juego.reiniciar()
        juego.tableroVer()

        for turno in range(9):
            actual = j1 if turno % 2 == 0 else j2
            print(f"Turno de {actual.get_nombre()} ({actual.get_simbolo()})")
            juego.jugada(actual.get_simbolo())
            juego.HuboGanador()

            if juego.ganador == j1.get_simbolo():
                j1.sumar_victoria()
                print(f"¡Ganó {j1.get_nombre()}!")
                break
            elif juego.ganador == j2.get_simbolo():
                j2.sumar_victoria()
                print(f"¡Ganó {j2.get_nombre()}!")
                break
        else:
            print("¡Empate!")

        print("\nMarcador actual:")
        print(j1)
        print(j2)

        repetir = input("\n¿Jugar otra ronda? (s/n): ").strip().lower()
        if repetir != "s":
            break
        
        
if __name__ == "__main__":
    main()
