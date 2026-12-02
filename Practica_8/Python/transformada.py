import math


def validar_lambda(lam):
    if lam <= 0:
        raise ValueError("lambda debe ser mayor que cero.")


def generar_exponenciales(uniformes, lam):
    validar_lambda(lam)
    return [-math.log(1.0 - u) / lam for u in uniformes]


def densidad_exponencial(x, lam):
    validar_lambda(lam)
    return lam * math.exp(-lam * x)
