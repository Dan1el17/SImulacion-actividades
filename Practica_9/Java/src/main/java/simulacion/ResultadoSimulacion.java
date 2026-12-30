package simulacion;

import java.util.List;

public record ResultadoSimulacion(
        DistribucionObjetivo distribucion,
        int cantidadCandidatos,
        List<Double> valoresAceptados) {

    public ResultadoSimulacion {
        valoresAceptados = List.copyOf(valoresAceptados);
    }

    public int cantidadAceptados() {
        return valoresAceptados.size();
    }

    public int cantidadRechazados() {
        return cantidadCandidatos - cantidadAceptados();
    }

    public double eficiencia() {
        return (double) cantidadAceptados() / cantidadCandidatos;
    }
}
