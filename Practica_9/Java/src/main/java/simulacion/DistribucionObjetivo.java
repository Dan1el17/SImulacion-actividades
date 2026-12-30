package simulacion;

public enum DistribucionObjetivo {
    LINEAL("f(x) = 2x", 1),
    CUADRATICA("f(x) = 3x^2", 2);

    private final String nombre;
    private final int potencia;

    DistribucionObjetivo(String nombre, int potencia) {
        this.nombre = nombre;
        this.potencia = potencia;
    }

    public String nombre() {
        return nombre;
    }

    public int constanteRechazo() {
        return potencia + 1;
    }

    public double eficienciaTeorica() {
        return 1.0 / constanteRechazo();
    }

    public double probabilidadAceptacion(double valorX) {
        return Math.pow(valorX, potencia);
    }
}
