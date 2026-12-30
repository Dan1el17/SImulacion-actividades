import unittest

import numpy as np

from aceptacion_rechazo.distribuciones import (
    DISTRIBUCION_CUADRATICA,
    DISTRIBUCION_LINEAL,
)
from aceptacion_rechazo.muestreador import MuestreadorAceptacionRechazo


class PruebasMuestreadorAceptacionRechazo(unittest.TestCase):
    def test_eficiencia_se_acerca_al_valor_teorico(self) -> None:
        for semilla, distribucion in enumerate(
            (DISTRIBUCION_LINEAL, DISTRIBUCION_CUADRATICA)
        ):
            muestreador = MuestreadorAceptacionRechazo(
                np.random.default_rng(semilla)
            )
            resultado = muestreador.simular(distribucion, 10_000)

            self.assertAlmostEqual(
                resultado.eficiencia,
                distribucion.eficiencia_teorica,
                delta=0.02,
            )
            self.assertEqual(
                resultado.cantidad_aceptados + resultado.cantidad_rechazados,
                10_000,
            )
            self.assertTrue(np.all(resultado.valores_aceptados >= 0))
            self.assertTrue(np.all(resultado.valores_aceptados <= 1))

    def test_cantidad_de_candidatos_debe_ser_positiva(self) -> None:
        muestreador = MuestreadorAceptacionRechazo(np.random.default_rng(1))

        with self.assertRaises(ValueError):
            muestreador.simular(DISTRIBUCION_LINEAL, 0)


if __name__ == "__main__":
    unittest.main()
