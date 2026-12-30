# Práctica 9: aceptación-rechazo de Von Neumann

## 1. Descripción del proyecto

Este proyecto implementa el método de aceptación-rechazo de Von Neumann para
generar muestras de las distribuciones objetivo de la guía, usando una
distribución uniforme `g(x) = 1` en `0 <= x <= 1`.

La práctica permite comparar candidatos aceptados y rechazados, calcular la
eficiencia experimental y contrastarla con la eficiencia teórica.

## 2. Tecnologías utilizadas

- Python 3.
- NumPy para generar números pseudoaleatorios y realizar operaciones numéricas.
- Matplotlib para generar las gráficas.
- Java 17 o posterior para la implementación de consola.

## 3. Instalación

### Python

Abre una terminal en la carpeta `Python/`. En Windows PowerShell, instala las
dependencias con:

```powershell
py -3 -m pip install -r requirements.txt
```

En Linux:

```sh
python3 -m pip install -r requirements.txt
```

En Windows también puedes usar `python` en lugar de `py -3` si ese comando está
disponible.

### Java

Se necesita un JDK 17 o posterior. No se requieren bibliotecas externas.

## 4. Uso

### Python en Windows

Desde la carpeta `Python/`, ejecuta:

```powershell
py -3 principal.py
py -3 -m unittest discover -s tests
```

### Python en Linux

Desde la carpeta `Python/`, ejecuta:

```sh
python3 principal.py
python3 -m unittest discover -s tests
```

En ambos sistemas, el programa ejecuta las simulaciones con 1 000, 5 000 y
10 000 candidatos para cada distribución. Imprime aceptados, rechazados y
eficiencia observada, y guarda las gráficas en `Python/resultados/`.

### Java

Desde la carpeta principal del proyecto, crea la carpeta de compilación. En
Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force Java/out | Out-Null
```

En Linux:

```sh
mkdir -p Java/out
```

Después, compila los archivos fuente con el mismo comando en ambos sistemas:

```sh
javac --release 17 -d Java/out Java/src/main/java/simulacion/DistribucionObjetivo.java Java/src/main/java/simulacion/MuestreadorAceptacionRechazo.java Java/src/main/java/simulacion/Principal.java Java/src/main/java/simulacion/ResultadoSimulacion.java
java -cp Java/out simulacion.Principal
```

Java imprime los conteos y las eficiencias experimentales y teóricas para las
dos distribuciones y los tres tamaños de muestra.

## 5. Estructura del proyecto

```text
Practica_9/
├── .gitignore
├── README.md
├── Python/
│   ├── aceptacion_rechazo/
│   │   ├── distribuciones.py   # Densidades y probabilidades de aceptación
│   │   ├── graficas.py         # Gráfica de candidatos e histogramas
│   │   └── muestreador.py      # Algoritmo y resultado de la simulación
│   ├── tests/
│   │   └── test_muestreador.py
│   ├── principal.py            # Punto de entrada
│   └── requirements.txt
└── Java/
    └── src/main/java/simulacion/
        ├── DistribucionObjetivo.java
        ├── MuestreadorAceptacionRechazo.java
        ├── Principal.java
        └── ResultadoSimulacion.java
```

## 6. Información adicional

Se implementan las dos distribuciones indicadas en la guía:

| Distribución objetivo | Constante `M` | Eficiencia teórica |
| --- | ---: | ---: |
| `f(x) = 2x` | 2 | 50 % |
| `f(x) = 3x^2` | 3 | 33.33 % |

Para la primera distribución el criterio de aceptación es `U <= X`; para la
segunda es `U <= X^2`. Las gráficas de Python muestran los candidatos
aceptados/rechazados y los histogramas de las muestras aceptadas comparados con
la densidad objetivo.

El archivo `.gitignore` excluye entornos virtuales, cachés, clases Java
compiladas y gráficas generadas. Las gráficas se crean al ejecutar el programa
y no se incluyen como archivos versionados.
