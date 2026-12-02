# Practica 8: generacion de variables aleatorias por Transformada Inversa

## Objetivo

Implementar el metodo de Transformada Inversa para generar variables aleatorias con distribuciones especificas. Generar variables uniformes y exponenciales, y comparar las muestras obtenidas con las distribuciones teoricas.

## Modelo matematico

- Uniforme: `f(u) = 1` para `0 <= u <= 1`.
- Exponencial: `f(x) = lambda * e^(-lambda*x)` para `x >= 0`.
- Acumulada: `F(x) = 1 - e^(-lambda*x)`.
- Inversa: `X = -ln(1 - U) / lambda`.
- Media teorica: `1 / lambda`.
- Varianza teorica: `1 / lambda^2`.
- Error porcentual: `|experimental - teorico| / teorico * 100`.

## Metodologia

1. Se genero una secuencia pseudoaleatoria congruencial con semilla 42 y parametros `a = 16807`, `c = 0`, `m = 2147483647`.
2. A partir de esa secuencia se generaron 10 000 numeros uniformes entre 0 y 1.
3. Se aplico la transformada inversa para obtener muestras exponenciales con `lambda = 0.5`, `1.0` y `2.0`.
4. Se calcularon las medidas experimentales y se compararon con las teoricas.
5. Se construyeron los histogramas y la grafica comparativa.

## Resultados

| λ | Media teorica | Media experimental | Varianza teorica | Varianza experimental |
|---|---|---|---|---|
| 0.5 | 2.00 | 1.971773 | 4.00 | 3.889439 |
| 1.0 | 1.00 | 0.985887 | 1.00 | 0.972360 |
| 2.0 | 0.50 | 0.492943 | 0.25 | 0.243090 |

Segun la tabla 1, en los tres casos los valores experimentales quedaron cerca de los valores teoricos. El error porcentual de la media fue 1.411347% y el de la varianza fue 2.764029%. Esto indica que la muestra generada se aproxima al modelo exponencial.

## Analisis de resultados

Al aumentar `lambda`, la media y la varianza disminuyen y los valores se concentran mas cerca de cero. Los errores se mantienen pequenos porque la muestra es suficientemente grande, aunque siempre existe variabilidad aleatoria por tratarse de una muestra finita.

## Preguntas de control

1. Porque primero necesitamos numeros entre 0 y 1 para poder transformarlos. A partir del uniforme se aplica la inversa y obtenemos la variable con la distribucion deseada.

2. La inversa hace el camino contrario: la acumulada entrega la probabilidad hasta cierto valor y la inversa devuelve el valor partiendo de esa probabilidad.

3. Porque la densidad es mas alta al inicio y va bajando, entonces la mayor parte de los datos caen cerca de cero.

4. La media y la varianza bajan al aumentar λ, por lo que los datos se agrupan mas cerca de cero.

5. Porque trabajamos con una cantidad limitada de datos y siempre hay variacion por azar. Tambien influyen el periodo finito del generador y el redondeo.

6. Sirve para varias distribuciones usando el mismo generador uniforme y es facil de aplicar. La condicion es conocer la inversa de la acumulada.

7. Para tiempos entre llegadas a una cola, entre fallas de una maquina, entre llamadas o entre eventos que ocurren de forma independiente.

## Conclusiones

1. Se logro implementar la transformada inversa y generar las variables uniformes y exponenciales pedidas, usando la misma muestra de partida para los tres valores de λ.

2. Al comparar las muestras con las distribuciones teoricas, los resultados experimentales quedaron cerca de los esperados y las graficas mostraron la forma de la exponencial.

3. El metodo resulto sencillo de aplicar y permitio cumplir los objetivos de la practica, confirmando que sirve para generar variables con una distribucion especifica.

## Recomendacion

Aumentar la cantidad de datos generados para que los resultados se acerquen mas a los valores teoricos.
