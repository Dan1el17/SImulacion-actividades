from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray


@dataclass(frozen=True)
class DistribucionObjetivo:
    nombre: str
    potencia: int

    @property
    def constante_rechazo(self) -> int:
        return self.potencia + 1

    @property
    def eficiencia_teorica(self) -> float:
        return 1 / self.constante_rechazo

    def densidad(self, valores_x: ArrayLike) -> NDArray[np.float64]:
        valores = np.asarray(valores_x, dtype=float)
        return self.constante_rechazo * np.power(valores, self.potencia)

    def probabilidad_aceptacion(
        self, valores_x: ArrayLike
    ) -> NDArray[np.float64]:
        return np.power(np.asarray(valores_x, dtype=float), self.potencia)


DISTRIBUCION_LINEAL = DistribucionObjetivo("f(x) = 2x", 1)
DISTRIBUCION_CUADRATICA = DistribucionObjetivo("f(x) = 3x²", 2)
