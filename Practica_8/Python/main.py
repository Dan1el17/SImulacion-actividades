from pathlib import Path

from experimento import ejecutar
from visualizacion import comparar_lambdas, histograma_exponencial, histograma_uniformes

RAIZ = Path(__file__).resolve().parents[1]
RESULTADOS = RAIZ / "Resultados"


def main():
    resultado = ejecutar()
    RESULTADOS.mkdir(parents=True, exist_ok=True)

    print(f"Uniformes generados: {len(resultado['uniformes'])}")
    print(f"Media uniforme: {resultado['uniformes_media']:.6f}")
    print(f"Varianza uniforme: {resultado['uniformes_varianza']:.6f}")

    muestra = resultado["muestras"][0.5]
    print("\nPrimeros 10 valores exponenciales (lambda=0.5):")
    for indice, valor in enumerate(muestra[:10], start=1):
        print(f"X{indice} = {valor:.6f}")
    print(f"Cantidad de datos generados: {len(muestra)}")

    print("\nComparacion de medidas estadisticas:")
    print(resultado["tabla"].to_string(index=False, float_format=lambda valor: f"{valor:.6f}"))

    tabla = resultado["tabla"]
    tabla.to_csv(RESULTADOS / "tabla_estadisticas.csv", index=False)
    histograma_uniformes(resultado["uniformes"], RESULTADOS / "histograma_uniformes.png")
    histograma_exponencial(muestra, 0.5, RESULTADOS / "histograma_exponencial_l05.png")
    comparar_lambdas(resultado["muestras"], RESULTADOS / "comparacion_lambdas.png")

    print(f"\nResultados guardados en: {RESULTADOS}")


if __name__ == "__main__":
    main()
