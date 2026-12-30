package simulacion;

import java.util.ArrayList;
import java.util.List;
import java.util.random.RandomGenerator;

public class MuestreadorAceptacionRechazo {
    private final RandomGenerator generadorAleatorio;

    public MuestreadorAceptacionRechazo(RandomGenerator generadorAleatorio) {
        this.generadorAleatorio = generadorAleatorio;
    }

    public ResultadoSimulacion simular(
            DistribucionObjetivo distribucion, int cantidadCandidatos) {
        if (cantidadCandidatos <= 0) {
            throw new IllegalArgumentException(
                    "La cantidad de candidatos debe ser mayor que cero.");
        }

        List<Double> valoresAceptados = new ArrayList<>();
        for (int indice = 0; indice < cantidadCandidatos; indice++) {
            double valorX = generadorAleatorio.nextDouble();
            double uniforme = generadorAleatorio.nextDouble();
            if (uniforme <= distribucion.probabilidadAceptacion(valorX)) {
                valoresAceptados.add(valorX);
            }
        }

        return new ResultadoSimulacion(
                distribucion, cantidadCandidatos, valoresAceptados);
    }
}
