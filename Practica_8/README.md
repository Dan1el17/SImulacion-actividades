# Practica 8: generacion de variables aleatorias por Transformada Inversa

> Un buen README permite entender, instalar y usar un proyecto rapidamente.

## Resumen rapido

Que hace -> Tecnologias -> Instalacion -> Configuracion -> Uso -> Estructura -> Informacion adicional.

## 1. Descripcion del proyecto

Practica de la asignatura Simulacion (quinto ciclo, unidad 2). Genera 10 000 numeros uniformes `U(0,1)` y los transforma en variables exponenciales con `X = -ln(1 - U) / lambda` para `lambda = 0.5`, `1.0` y `2.0`. Compara las medidas experimentales con las teoricas y guarda histogramas y una grafica comparativa.

Problema que resuelve: obtener muestras con una distribucion especifica usando como entrada un solo generador uniforme.

Objetivos:

- Implementar el metodo de Transformada Inversa para generar variables con distribuciones especificas.
- Generar variables uniformes y exponenciales.
- Comparar las muestras obtenidas con las distribuciones teoricas.

## 2. Tecnologias utilizadas

- Python 3.9 o posterior.
- NumPy, Pandas y Matplotlib (ver `requirements.txt`).
- JDK 11 o posterior.
- Entorno de desarrollo: Visual Studio Code, IntelliJ IDEA, Eclipse o NetBeans.

## 3. Instalacion

Desde la carpeta `Practica_8`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows el entorno se activa con `.venv\Scripts\activate`.

Para compilar la parte en Java:

```bash
javac --release 11 Java/*.java
```

## 4. Uso

Ejecutar Python:

```bash
python Python/main.py
```

Ejecutar Java con el generador congruencial (por defecto):

```bash
java -cp Java Main
```

Ejecutar Java con `java.util.Random`:

```bash
java -cp Java Main java
```

La consola muestra la media y varianza de los uniformes, los primeros 10 valores exponenciales, la cantidad de datos y la tabla comparativa. Los archivos generados se guardan en `Resultados/`.

## 5. Configuracion

Los parametros se pueden cambiar en estos archivos:

- `Python/experimento.py`: `CANTIDAD = 10_000` y `LAMBDAS = (0.5, 1.0, 2.0)`.
- `Python/estrategia.py`: semilla `42`.
- `Python/generador.py`: generador congruencial `a = 16807`, `c = 0`, `m = 2147483647`.
- `Java/Main.java`: `CANTIDAD`, `SEMILLA` y `LAMBDAS`.
- `Java/GeneradorCongruencial.java`: los mismos parametros del generador.

Relaciones utilizadas:

- Inversa: `X = -ln(1 - U) / lambda`.
- Media teorica: `1 / lambda`.
- Varianza teorica: `1 / lambda^2`.
- Error porcentual: `|experimental - teorico| / teorico * 100`.

## 6. Estructura del proyecto

```text
Practica_8/
├── README.md
├── requirements.txt
├── .gitignore
├── Python/
│   ├── main.py
│   ├── generador.py
│   ├── estrategia.py
│   ├── transformada.py
│   ├── experimento.py
│   ├── visualizacion.py
│   └── requirements.txt
├── Java/
│   ├── Main.java
│   ├── GeneradorAleatorio.java
│   ├── GeneradorCongruencial.java
│   ├── GeneradorJavaRandom.java
│   ├── TransformadaInversa.java
│   └── Estadisticas.java
├── Informe/
│   ├── plantilla_informe.md
│   └── informe_resultados.md
└── Resultados/
    ├── tabla_estadisticas.csv
    ├── histograma_uniformes.png
    ├── histograma_exponencial_l05.png
    └── comparacion_lambdas.png
```

## 7. Informacion adicional

- Resultados y capturas: `Resultados/tabla_estadisticas.csv`, `Resultados/histograma_uniformes.png`, `Resultados/histograma_exponencial_l05.png` y `Resultados/comparacion_lambdas.png`.
- Documentacion del trabajo: modelo matematico, tabla de resultados, analisis, preguntas de control, conclusiones y recomendacion en `Informe/informe_resultados.md`.
- Licencia: proyecto educativo de clase, sin licencia formal definida.
- Contribuciones: trabajo individual; no se aceptan contribuciones externas.
