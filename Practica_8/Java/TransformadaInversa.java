public final class TransformadaInversa {
    private TransformadaInversa() {
    }

    public static void validarLambda(double lambda) {
        if (lambda <= 0) {
            throw new IllegalArgumentException("lambda debe ser mayor que cero.");
        }
    }

    public static double[] generarExponenciales(double[] uniformes, double lambda) {
        validarLambda(lambda);
        double[] datos = new double[uniformes.length];
        for (int i = 0; i < uniformes.length; i++) {
            datos[i] = -Math.log(1.0 - uniformes[i]) / lambda;
        }
        return datos;
    }

    public static double densidadExponencial(double x, double lambda) {
        validarLambda(lambda);
        return lambda * Math.exp(-lambda * x);
    }
}
