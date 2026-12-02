MODULO = 2_147_483_647
MULTIPLICADOR = 16_807
INCREMENTO = 0


class GeneradorCongruencial:
    def __init__(self, semilla=42):
        if not 1 <= semilla < MODULO:
            raise ValueError(f"La semilla debe estar entre 1 y {MODULO - 1}.")
        self.estado = semilla

    def siguiente(self):
        self.estado = (MULTIPLICADOR * self.estado + INCREMENTO) % MODULO
        return self.estado / MODULO

    def generar(self, cantidad):
        return [self.siguiente() for _ in range(cantidad)]
