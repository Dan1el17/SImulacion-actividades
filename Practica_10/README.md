# Práctica 10 - Análisis y generación computacional de distribuciones de probabilidad

## 1. Descripción del proyecto

Aplicación de simulación desarrollada en Python para generar variables aleatorias mediante el método de aceptación-rechazo, analizar sus medidas estadísticas y comparar los resultados experimentales con los valores teóricos.

El programa estudia nueve distribuciones: Uniforme, Beta, Erlang, Triangular, Exponencial, Gamma, Poisson, Johnson SU y Normal. Incluye una interfaz gráfica para configurar los experimentos, consultar los resultados y visualizar las distribuciones.

La implementación utiliza la arquitectura Modelo-Vista-Controlador (MVC) y el principio KISS (*Keep It Simple, Stupid*) para mantener el código sencillo y modular.

## 2. Tecnologías utilizadas

| Tecnología | Función |
| --- | --- |
| Python 3 | Lenguaje de programación. |
| NumPy | Generación de candidatos pseudoaleatorios y cálculo estadístico. |
| SciPy | Distribuciones de probabilidad, densidades, masas y medidas teóricas. |
| Matplotlib | Histogramas y representaciones gráficas. |
| Pandas | Organización y exportación de resultados en CSV. |
| Tkinter | Interfaz gráfica de usuario. |

## 3. Requisitos e instalación

### Requisitos

- Python 3 con soporte para `venv` y `pip`.
- Tkinter para ejecutar la interfaz gráfica.
- Dependencias especificadas en `requirements.txt`.

Ejecutar los siguientes comandos desde la carpeta que contiene `main.py` y `requirements.txt`.

### Crear un entorno virtual (recomendado)

```bash
python -m venv .venv
```

Activar el entorno virtual:

**Linux y macOS (Bash o Zsh):**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

Si el comando `python` no está disponible, utilizar `python3` o, en Windows, `py -3` para crear el entorno.

### Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

Para comprobar la disponibilidad de Tkinter:

```bash
python -m tkinter
```

Si Tkinter no está disponible, instalar el soporte Tcl/Tk correspondiente al sistema operativo. No es necesario para la ejecución sin interfaz gráfica.

## 4. Configuración

Los parámetros generales del experimento se pueden modificar desde la interfaz gráfica.

| Parámetro | Valor predeterminado | Valores permitidos |
| --- | ---: | --- |
| Cantidad de muestras por distribución | 10000 | 1 a 1000000 |
| Semilla pseudoaleatoria | 2026 | 0 a 4294967295 |

Con la configuración predeterminada se generan 90 000 valores aceptados en total. Los parámetros de las distribuciones se definen en `modelo.py`:

| Distribución | Parámetros |
| --- | --- |
| Uniforme | a = 2, b = 8 |
| Beta | α = 2, β = 3 |
| Erlang | k = 3, θ = 2 |
| Triangular | a = 2, moda = 5, b = 10 |
| Exponencial | θ = 3 |
| Gamma | k = 2.5, θ = 1.4 |
| Poisson | λ = 4 |
| Johnson SU | a = -0.5, b = 1.6, localización = 0, escala = 2 |
| Normal | μ = 10, σ = 2 |

En Erlang, Exponencial y Gamma, θ representa el parámetro de escala. Si se modifican los parámetros de las distribuciones en el código, se deben ajustar también las propuestas y probabilidades de aceptación correspondientes en `modelo.py`.

## 5. Uso y ejecución

### Ejecutar con interfaz gráfica

```bash
python main.py
```

1. Introducir la cantidad de muestras por distribución y la semilla.
2. Pulsar **Generar** para ejecutar la simulación.
3. Seleccionar una distribución de la tabla para visualizar su gráfica.
4. Consultar los archivos generados en la carpeta `resultados/`.

### Ejecutar sin interfaz gráfica

```bash
python main.py --sin-gui
```

Esta modalidad utiliza los valores predeterminados, muestra la tabla comparativa en la consola y guarda el CSV y las nueve gráficas sin abrir ventanas.

## 6. Estructura del proyecto

```text
Practica_10_KISS/
├── main.py
├── modelo.py
├── vista.py
├── controlador.py
├── requirements.txt
├── README.md
├── .gitignore
└── resultados/
    ├── comparacion.csv
    └── graficas/
        ├── uniforme.png
        ├── beta.png
        ├── erlang.png
        ├── triangular.png
        ├── exponencial.png
        ├── gamma.png
        ├── poisson.png
        ├── johnson_su.png
        └── normal.png
```

| Archivo o directorio | Descripción |
| --- | --- |
| `main.py` | Punto de entrada del programa. |
| `modelo.py` | Define las distribuciones, genera las muestras y calcula las estadísticas. |
| `vista.py` | Implementa la interfaz gráfica, las visualizaciones y la exportación de resultados. |
| `controlador.py` | Coordina los experimentos y conecta el modelo con la vista. |
| `requirements.txt` | Dependencias de Python. |
| `resultados/` | Tabla comparativa y gráficas generadas. |

## 7. Información adicional

### Método de aceptación-rechazo

Se genera un candidato `x` mediante una distribución propuesta `g` y un número uniforme independiente `u`. El candidato se acepta si:

$$
u < \frac{f(x)}{M\,g(x)}
$$

Donde `f` es la distribución objetivo y `M` es una constante que acota la razón entre las densidades o masas. El proceso se repite hasta obtener la cantidad de valores aceptados solicitada. En Johnson SU, el método se aplica sobre una variable normal latente que posteriormente se transforma.

Para las propuestas implementadas, la eficiencia teórica es del 50 % en ocho distribuciones y del 56,25 % en Beta(2,3).

### Resultados generados

- Media, varianza y desviación estándar teóricas y experimentales.
- Número de intentos y valores aceptados, y tasas de aceptación teórica y experimental.
- Tabla comparativa de las nueve distribuciones en `resultados/comparacion.csv`.
- Nueve gráficas con histogramas, densidad o masa teórica, medias teóricas y experimentales, escalas y leyendas.

La varianza experimental se calcula con divisor N (`ddof=0`). Las gráficas continuas incluyen toda la muestra, incluidos sus valores extremos.

Los resultados se reemplazan en cada nueva ejecución. Mantener la misma semilla y configuración de software permite reproducir el experimento.
