package simulacion;

public class Principal {
    private static final int[] CANTIDADES_CANDIDATOS = {1_000, 5_000, 10_000};

    public static void main(String[] argumentos) {
        MuestreadorAceptacionRechazo muestreador =
                new MuestreadorAceptacionRechazo(new java.util.Random());

        for (DistribucionObjetivo distribucion : DistribucionObjetivo.values()) {
            mostrarResultados(distribucion, muestreador);
        }
    }

    private static void mostrarResultados(
            DistribucionObjetivo distribucion,
            MuestreadorAceptacionRechazo muestreador) {
        System.out.printf("%nDistribución objetivo: %s%n", distribucion.nombre());
        System.out.printf(
                "Eficiencia teórica: %.2f%%%n",
                distribucion.eficienciaTeorica() * 100);
        System.out.printf(
                "%12s %12s %12s %12s%n",
                "Candidatos", "Aceptados", "Rechazados", "Eficiencia");

        for (int cantidadCandidatos : CANTIDADES_CANDIDATOS) {
            ResultadoSimulacion resultado =
                    muestreador.simular(distribucion, cantidadCandidatos);
            System.out.printf(
                    "%12d %12d %12d %11.2f%%%n",
                    resultado.cantidadCandidatos(),
                    resultado.cantidadAceptados(),
                    resultado.cantidadRechazados(),
                    resultado.eficiencia() * 100);
        }
    }
}
