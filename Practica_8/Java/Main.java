import java.util.Locale;

public class Main {
    private static final int CANTIDAD = 10_000;
    private static final long SEMILLA = 42L;
    private static final double[] LAMBDAS = {0.5, 1.0, 2.0};

    public static void main(String[] args) {
        GeneradorAleatorio generador = crearGenerador(args);
        double[] uniformes = generarUniformes(generador, CANTIDAD);

        System.out.println("Uniformes generados: " + uniformes.length);
        System.out.printf(Locale.ROOT, "Media uniforme: %.6f%n", Estadisticas.media(uniformes));
        System.out.printf(Locale.ROOT, "Varianza uniforme: %.6f%n", Estadisticas.varianza(uniformes));
        mostrarHistograma(uniformes, 10, 0.0, 1.0, "Histograma de U(0,1)");

        double[] primeraMuestra = TransformadaInversa.generarExponenciales(uniformes, 0.5);
        System.out.println("\nPrimeros 10 valores exponenciales (lambda=0.5):");
        for (int i = 0; i < 10; i++) {
            System.out.printf(Locale.ROOT, "X%d = %.6f%n", i + 1, primeraMuestra[i]);
        }
        System.out.println("Cantidad de datos generados: " + primeraMuestra.length);

        System.out.println("\nDensidad teorica f(x) = lambda * exp(-lambda*x) para lambda=0.5:");
        for (int x = 0; x <= 4; x++) {
            System.out.printf(Locale.ROOT, "f(%d) = %.6f%n", x, TransformadaInversa.densidadExponencial(x, 0.5));
        }

        System.out.println("\nComparacion de medidas estadisticas:");
        System.out.printf(Locale.ROOT, "%6s %12s %14s %13s %15s %12s %12s%n",
                "lambda", "mediaTeo", "mediaExp", "varTeo", "varExp", "errMedia%", "errVar%");
        for (double lambda : LAMBDAS) {
            double[] datos = lambda == 0.5
                    ? primeraMuestra
                    : TransformadaInversa.generarExponenciales(uniformes, lambda);
            double mediaTeo = 1.0 / lambda;
            double varianzaTeo = 1.0 / (lambda * lambda);
            double mediaExp = Estadisticas.media(datos);
            double varianzaExp = Estadisticas.varianza(datos);
            System.out.printf(Locale.ROOT, "%6.1f %12.6f %14.6f %13.6f %15.6f %12.4f %12.4f%n",
                    lambda, mediaTeo, mediaExp, varianzaTeo, varianzaExp,
                    Estadisticas.errorPorcentual(mediaExp, mediaTeo),
                    Estadisticas.errorPorcentual(varianzaExp, varianzaTeo));
            mostrarHistograma(datos, 10, 0.0, Math.min(10.0, 8.0 / lambda),
                    "Histograma exponencial lambda=" + lambda);
        }
    }

    private static GeneradorAleatorio crearGenerador(String[] args) {
        if (args.length > 0 && args[0].equals("java")) {
            return new GeneradorJavaRandom(SEMILLA);
        }
        return new GeneradorCongruencial(SEMILLA);
    }

    private static double[] generarUniformes(GeneradorAleatorio generador, int cantidad) {
        double[] datos = new double[cantidad];
        for (int i = 0; i < cantidad; i++) {
            datos[i] = generador.siguiente();
        }
        return datos;
    }

    private static void mostrarHistograma(double[] datos, int clases, double min, double max, String titulo) {
        int[] frecuencias = new int[clases];
        double ancho = (max - min) / clases;
        for (double dato : datos) {
            int indice = (int) ((dato - min) / ancho);
            if (indice >= 0 && indice < clases) {
                frecuencias[indice]++;
            }
        }

        int mayor = 0;
        for (int frecuencia : frecuencias) {
            mayor = Math.max(mayor, frecuencia);
        }

        System.out.println("\n" + titulo);
        for (int i = 0; i < clases; i++) {
            StringBuilder barra = new StringBuilder();
            int longitud = (int) Math.round(40.0 * frecuencias[i] / mayor);
            for (int j = 0; j < longitud; j++) {
                barra.append('#');
            }
            System.out.printf(Locale.ROOT, "[%6.2f-%6.2f) %5d |%s%n",
                    min + i * ancho, min + (i + 1) * ancho, frecuencias[i], barra);
        }
    }
}
