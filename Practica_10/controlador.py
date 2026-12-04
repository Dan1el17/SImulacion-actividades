"""Controlador: conecta el modelo con la vista."""
import numpy as np
from modelo import DISTRIBUCIONES, generar_muestras, calcular_estadisticas
from vista import guardar_resultados


def ejecutar(cantidad=10000, semilla=2026):
    if not 1 <= cantidad <= 1000000:
        raise ValueError('La cantidad debe estar entre 1 y 1000000.')
    if not 0 <= semilla < 2**32:
        raise ValueError('La semilla debe estar entre 0 y 4294967295.')
    resultados = []
    semillas = np.random.SeedSequence(semilla).spawn(len(DISTRIBUCIONES))
    for datos, semilla_individual in zip(DISTRIBUCIONES, semillas):
        nombre, teorica, parametros, tasa = datos
        azar = np.random.default_rng(semilla_individual)
        muestras, intentos = generar_muestras(nombre, cantidad, azar, tasa)
        fila = calcular_estadisticas(nombre, teorica, parametros, muestras, intentos, tasa)
        resultados.append((nombre, teorica, muestras, fila))
    tabla = guardar_resultados(resultados)
    print(tabla.round(4).to_string(index=False))
    return resultados
