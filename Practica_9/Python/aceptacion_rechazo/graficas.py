from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from aceptacion_rechazo.muestreador import ResultadoSimulacion


def guardar_grafica_resultados(
    resultados: list[ResultadoSimulacion], directorio_salida: Path
) -> Path:
    if not resultados:
        raise ValueError("Se necesita al menos una simulación para graficar.")

    distribucion = resultados[0].distribucion
    if any(resultado.distribucion != distribucion for resultado in resultados):
        raise ValueError("Las simulaciones deben usar la misma distribución.")

    directorio_salida.mkdir(parents=True, exist_ok=True)
    figura, ejes = plt.subplots(2, 2, figsize=(12, 8))
    resultado_candidatos = resultados[-1]
    aceptados = resultado_candidatos.mascara_aceptados

    ejes[0, 0].scatter(
        resultado_candidatos.candidatos[aceptados],
        resultado_candidatos.uniformes[aceptados],
        s=8,
        alpha=0.45,
        label="Aceptados",
    )
    ejes[0, 0].scatter(
        resultado_candidatos.candidatos[~aceptados],
        resultado_candidatos.uniformes[~aceptados],
        s=8,
        alpha=0.35,
        label="Rechazados",
    )
    valores_x_curva = np.linspace(0, 1, 200)
    ejes[0, 0].plot(
        valores_x_curva,
        distribucion.probabilidad_aceptacion(valores_x_curva),
        color="black",
        label="Límite de aceptación",
    )
    ejes[0, 0].set(
        title=f"Candidatos (N={len(resultado_candidatos.candidatos)})",
        xlabel="X",
        ylabel="U",
        xlim=(0, 1),
        ylim=(0, 1),
    )
    ejes[0, 0].legend()

    valores_x_densidad = np.linspace(0, 1, 200)
    for eje, resultado in zip(ejes.flat[1:], resultados):
        eje.hist(
            resultado.valores_aceptados,
            bins=30,
            range=(0, 1),
            density=True,
            alpha=0.65,
            label="Muestra aceptada",
        )
        eje.plot(
            valores_x_densidad,
            distribucion.densidad(valores_x_densidad),
            color="red",
            linewidth=2,
            label=f"Densidad objetivo {distribucion.nombre}",
        )
        eje.set(
            title=f"Histograma (N={len(resultado.candidatos)})",
            xlabel="x",
            ylabel="Densidad",
            xlim=(0, 1),
        )
        eje.legend()

    figura.tight_layout()
    nombre_distribucion = (
        "lineal" if distribucion.potencia == 1 else "cuadratica"
    )
    ruta_salida = directorio_salida / f"resultados_{nombre_distribucion}.png"
    figura.savefig(ruta_salida, dpi=150)
    plt.close(figura)
    return ruta_salida
