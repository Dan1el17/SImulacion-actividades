from dataclasses import dataclass

import numpy as np
from numpy.random import Generator
from numpy.typing import NDArray

from aceptacion_rechazo.distribuciones import DistribucionObjetivo


@dataclass(frozen=True)
class ResultadoSimulacion:
    distribucion: DistribucionObjetivo
    candidatos: NDArray[np.float64]
    uniformes: NDArray[np.float64]
    mascara_aceptados: NDArray[np.bool_]

    @property
    def valores_aceptados(self) -> NDArray[np.float64]:
        return self.candidatos[self.mascara_aceptados]

    @property
    def cantidad_aceptados(self) -> int:
        return int(np.count_nonzero(self.mascara_aceptados))

    @property
    def cantidad_rechazados(self) -> int:
        return len(self.candidatos) - self.cantidad_aceptados

    @property
    def eficiencia(self) -> float:
        return self.cantidad_aceptados / len(self.candidatos)


class MuestreadorAceptacionRechazo:
    def __init__(self, generador_aleatorio: Generator) -> None:
        self._generador_aleatorio = generador_aleatorio

    def simular(
        self, distribucion: DistribucionObjetivo, cantidad_candidatos: int
    ) -> ResultadoSimulacion:
        if cantidad_candidatos <= 0:
            raise ValueError(
                "La cantidad de candidatos debe ser mayor que cero."
            )

        candidatos = self._generador_aleatorio.random(cantidad_candidatos)
        uniformes = self._generador_aleatorio.random(cantidad_candidatos)
        mascara_aceptados = (
            uniformes <= distribucion.probabilidad_aceptacion(candidatos)
        )
        return ResultadoSimulacion(
            distribucion, candidatos, uniformes, mascara_aceptados
        )
