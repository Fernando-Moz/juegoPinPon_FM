import time


class PinPon:
    """Tu clase original: calcula la respuesta correcta para cada número."""

    def __init__(self, reglas=None):
        self.reglas = reglas or {3: "pin", 5: "pon"}

    def evaluar(self, n):
        texto = "".join(p for d, p in self.reglas.items() if n % d == 0)
        return texto or str(n)

    def rango(self, inicio, fin):
        return [self.evaluar(n) for n in range(inicio, fin + 1)]


class Juego:
    """El juego: el programa dice un número y el jugador escribe lo que toca."""

    def __init__(self, reglas=None, vidas=3, limite=None, fin=50):
        self.pinpon = PinPon(reglas)
        self.vidas = vidas
        self.limite = limite      # segundos máximos por respuesta (None = sin límite)
        self.fin = fin            # número final para ganar
        self.puntos = 0
        self.racha = 0
        self.mejor_racha = 0

    def explicar(self):
        print("\nREGLAS DEL JUEGO")
        for divisor, palabra in self.pinpon.reglas.items():
            print(f"  Si el número es múltiplo de {divisor} escribe '{palabra}'")
        print("  Si es múltiplo de varios, junta las palabras (ej: pinpon)")
        print("  Si no es múltiplo de ninguno, escribe el propio número")
        print(f"  Tienes {self.vidas} vidas. Objetivo: llegar al {self.fin}.")
        if self.limite:
            print(f"  Tiempo máximo por respuesta: {self.limite} s")

    def acertar(self, segundos):
        self.racha += 1
        self.mejor_racha = max(self.mejor_racha, self.racha)
        bonus = 2 if self.racha >= 5 else 0           # bonus por racha de 5 o más
        rapido = 1 if segundos < 2 else 0             # bonus por responder rápido
        ganados = 1 + bonus + rapido
        self.puntos += ganados
        print(f"  ✓ Correcto (+{ganados})  Racha: {self.racha}")

    def fallar(self, correcta, motivo):
        self.vidas -= 1
        self.racha = 0
        print(f"  ✗ {motivo}. Era '{correcta}'. Vidas: {self.vidas}")

    def jugar(self):
        self.explicar()
        input("\nPulsa Enter para empezar...")
        for n in range(1, self.fin + 1):
            correcta = self.pinpon.evaluar(n)
            inicio = time.time()
            respuesta = input(f"\nNúmero {n}: ").strip().lower()
            segundos = time.time() - inicio

            if respuesta == "salir":
                print("Has abandonado la partida.")
                break
            if self.limite and segundos > self.limite:
                self.fallar(correcta, f"Tarde ({segundos:.1f} s)")
            elif respuesta == correcta:
                self.acertar(segundos)
            else:
                self.fallar(correcta, "Incorrecto")

            if self.vidas == 0:
                print("\n💀 Te quedaste sin vidas.")
                break
        else:
            print("\n🏆 ¡Has completado todo el reto!")
        self.resumen()

    def resumen(self):
        print("\n--- RESULTADO ---")
        print(f"Puntos: {self.puntos}")
        print(f"Mejor racha: {self.mejor_racha}")
        print(f"Vidas restantes: {self.vidas}")


def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"  Escribe un número entre {minimo} y {maximo}.")
        except ValueError:
            print("  Eso no es un número entero.")


def menu():
    print("=== PINPON: EL JUEGO ===")
    print("1. Clásico (pin = 3, pon = 5)")
    print("2. Difícil (pin = 3, pon = 5, ping = 7, con tiempo límite)")
    print("3. Personalizado (tú eliges las reglas)")
    opcion = pedir_entero("Elige modo: ", 1, 3)

    if opcion == 1:
        return Juego(fin=50)
    if opcion == 2:
        return Juego({3: "pin", 5: "pon", 7: "ping"}, vidas=3, limite=5, fin=60)

    reglas = {}
    cantidad = pedir_entero("¿Cuántas reglas? (1-4): ", 1, 4)
    for i in range(1, cantidad + 1):
        divisor = pedir_entero(f"  Regla {i} - divisor (2-20): ", 2, 20)
        palabra = input(f"  Regla {i} - palabra: ").strip().lower()
        reglas[divisor] = palabra
    vidas = pedir_entero("Vidas (1-10): ", 1, 10)
    fin = pedir_entero("Llegar hasta el número (10-200): ", 10, 200)
    return Juego(reglas, vidas=vidas, fin=fin)


if __name__ == "__main__":
    while True:
        menu().jugar()
        if input("\n¿Jugar otra vez? (s/n): ").strip().lower() != "s":
            print("¡Gracias por jugar!")
            break