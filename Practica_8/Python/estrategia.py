from generador import GeneradorCongruencial

SEMILLA = 42


def crear_generador(semilla=SEMILLA):
    return GeneradorCongruencial(semilla)


def generar_uniformes(cantidad, semilla=SEMILLA):
    return crear_generador(semilla).generar(cantidad)
