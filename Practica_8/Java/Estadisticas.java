public final class Estadisticas {
    private Estadisticas() {
    }

    public static double media(double[] datos) {
        double suma = 0.0;
        for (double dato : datos) {
            suma += dato;
        }
        return suma / datos.length;
    }

    public static double varianza(double[] datos) {
        double media = media(datos);
        double suma = 0.0;
        for (double dato : datos) {
            double diferencia = dato - media;
            suma += diferencia * diferencia;
        }
        return suma / datos.length;
    }

    public static double errorPorcentual(double experimental, double teorico) {
        return Math.abs(experimental - teorico) / teorico * 100.0;
    }
}
