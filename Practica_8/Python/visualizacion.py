from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from transformada import densidad_exponencial


def _preparar(ruta):
    destino = Path(ruta)
    destino.parent.mkdir(parents=True, exist_ok=True)
    return destino


def histograma_uniformes(uniformes, ruta):
    destino = _preparar(ruta)
    plt.figure(figsize=(8, 5))
    plt.hist(uniformes, bins=50, range=(0, 1), color="steelblue", edgecolor="white")
    plt.title("Histograma de U(0,1)")
    plt.xlabel("Valor")
    plt.ylabel("Frecuencia")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(destino)
    plt.close()


def histograma_exponencial(datos, lam, ruta):
    destino = _preparar(ruta)
    plt.figure(figsize=(8, 5))
    plt.hist(
        datos,
        bins=50,
        density=True,
        alpha=0.7,
        color="steelblue",
        edgecolor="white",
        label="Muestra",
    )
    x = np.linspace(0, max(datos) * 1.05, 400)
    y = [densidad_exponencial(valor, lam) for valor in x]
    plt.plot(x, y, color="crimson", linewidth=2, label=f"Teorica lambda={lam}")
    plt.title(f"Transformada inversa: exponencial con lambda={lam}")
    plt.xlabel("x")
    plt.ylabel("Densidad")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(destino)
    plt.close()


def comparar_lambdas(muestras, ruta):
    destino = _preparar(ruta)
    mayor = max(max(datos) for datos in muestras.values())
    x = np.linspace(0, mayor * 1.05, 400)
    colores = ["steelblue", "seagreen", "darkorange"]

    plt.figure(figsize=(9, 5))
    for (lam, datos), color in zip(muestras.items(), colores):
        plt.hist(datos, bins=50, density=True, alpha=0.25, color=color, label=f"lambda={lam}")
        y = [densidad_exponencial(valor, lam) for valor in x]
        plt.plot(x, y, color=color, linewidth=2)

    plt.title("Comparacion de la exponencial al variar lambda")
    plt.xlabel("x")
    plt.ylabel("Densidad")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(destino)
    plt.close()
