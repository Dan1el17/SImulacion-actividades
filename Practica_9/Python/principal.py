from pathlib import Path

import numpy as np

from aceptacion_rechazo.distribuciones import (
    DISTRIBUCION_CUADRATICA,
    DISTRIBUCION_LINEAL,
    DistribucionObjetivo,
)
from aceptacion_rechazo.graficas import guardar_grafica_resultados
from aceptacion_rechazo.muestreador import (
    MuestreadorAceptacionRechazo,
    ResultadoSimulacion,
)


CANTIDADES_CANDIDATOS = (1_000, 5_000, 10_000)


def mostrar_resultados(
    distribucion: DistribucionObjetivo, resultados: list[ResultadoSimulacion]
) -> None:
    print(f"\nDistribución objetivo: {distribucion.nombre}")
    print(f"Eficiencia teórica: {distribucion.eficiencia_teorica:.2%}")
    print(f"{'Candidatos':>12} {'Aceptados':>12} {'Rechazados':>12} {'Eficiencia':>12}")
    for resultado in resultados:
        print(
            f"{len(resultado.candidatos):12d} "
            f"{resultado.cantidad_aceptados:12d} "
            f"{resultado.cantidad_rechazados:12d} "
            f"{resultado.eficiencia:11.2%}"
        )


def principal() -> None:
    generador_aleatorio = np.random.default_rng()
    muestreador = MuestreadorAceptacionRechazo(generador_aleatorio)
    distribuciones = (DISTRIBUCION_LINEAL, DISTRIBUCION_CUADRATICA)
    directorio_salida = Path(__file__).parent / "resultados"

    for distribucion in distribuciones:
        resultados = [
            muestreador.simular(distribucion, cantidad)
            for cantidad in CANTIDADES_CANDIDATOS
        ]
        mostrar_resultados(distribucion, resultados)
        ruta_grafica = guardar_grafica_resultados(resultados, directorio_salida)
        print(f"Gráficas guardadas en: {ruta_grafica}")


if __name__ == "__main__":
    principal()
