from statistics import pvariance

import pandas as pd

from estrategia import generar_uniformes
from transformada import generar_exponenciales

CANTIDAD = 10_000
LAMBDAS = (0.5, 1.0, 2.0)


def media(valores):
    return sum(valores) / len(valores)


def varianza(valores):
    return pvariance(valores)


def error_porcentual(experimental, teorico):
    return abs(experimental - teorico) / teorico * 100


def ejecutar(cantidad=CANTIDAD, lambdas=LAMBDAS, semilla=42):
    uniformes = generar_uniformes(cantidad, semilla)

    filas = []
    muestras = {}
    for lam in lambdas:
        datos = generar_exponenciales(uniformes, lam)
        muestras[lam] = datos
        media_teorica = 1.0 / lam
        varianza_teorica = 1.0 / (lam * lam)
        media_experimental = media(datos)
        varianza_experimental = varianza(datos)
        filas.append(
            {
                "lambda": lam,
                "media_teorica": media_teorica,
                "media_experimental": media_experimental,
                "varianza_teorica": varianza_teorica,
                "varianza_experimental": varianza_experimental,
                "error_media_pct": error_porcentual(media_experimental, media_teorica),
                "error_varianza_pct": error_porcentual(varianza_experimental, varianza_teorica),
                "cantidad": len(datos),
            }
        )

    return {
        "uniformes": uniformes,
        "muestras": muestras,
        "tabla": pd.DataFrame(filas),
        "uniformes_media": media(uniformes),
        "uniformes_varianza": varianza(uniformes),
    }
