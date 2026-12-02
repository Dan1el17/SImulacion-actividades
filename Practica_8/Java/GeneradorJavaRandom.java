import java.util.Random;

public final class GeneradorJavaRandom implements GeneradorAleatorio {
    private final Random random;

    public GeneradorJavaRandom(long semilla) {
        random = new Random(semilla);
    }

    @Override
    public double siguiente() {
        return random.nextDouble();
    }
}
