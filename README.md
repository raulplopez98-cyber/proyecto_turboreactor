# proyecto_turboreactor

**Cálculo y análisis termodinámico de flujo compresible de aire en una tobera
convergente-divergente de un turborreactor de 27,300 lbf de empuje,
considerando modelos de gas ideal y gas real en condiciones de crucero**

Calculadora local de propiedades termodinámicas basada en análisis isentrópico
1-D con número de Mach variable y comparación de tres modelos de ecuación de
estado: gas ideal, Van der Waals y Beattie-Bridgeman.

| Campo | Valor |
| ----- | ----- |
| Institución | Instituto Politécnico Nacional |
| Escuela | ESIME Azcapotzalco |
| Carrera | Ingeniería Mecánica |
| Periodo | 2026-1 |
| Versión | v2.0 MVP Académico Comparativo |

---

## Aviso técnico

> ⚠️ **Este software implementa un modelo isentrópico simplificado.**
> Los resultados obtenidos son **aproximaciones académicas** y **no deben
> utilizarse para certificación aeronáutica, diseño operacional real ni
> toma de decisiones de seguridad.**

---

## Objetivo

Proporcionar una herramienta interactiva que permita analizar las propiedades
termodinámicas y geométricas del flujo a lo largo de una tobera
convergente-divergente de turbofán mediante relaciones isentrópicas
simplificadas y comparar los resultados obtenidos con tres modelos de
ecuación de estado: gas ideal, Van der Waals y Beattie-Bridgeman.
La herramienta está orientada a estudios académicos de diseño preliminar,
validación numérica y exploración paramétrica.

---

## Cambios principales de la versión comparativa (v2.0)

- **Gasto másico estimado a partir de condiciones de vuelo.** El usuario ya no
  captura ṁ directamente; en su lugar ingresa el empuje del motor F [lbf] y
  la velocidad de crucero v [km/h]. El programa calcula ṁ = F/v como estimación
  académica simplificada.
- **Tres modelos de densidad comparados.** Junto con el gas ideal se calculan
  las densidades por Van der Waals y Beattie-Bridgeman mediante Newton-Raphson.
- **Constantes internas del aire.** γ y R ya no son parámetros de entrada;
  se usan valores fijos para aire seco seco (ver sección siguiente).
- **Gráficas comparativas** entre los tres modelos para densidad, área y radio.
- **Punto de muestra** que permite inspeccionar una rebanada específica de la
  tobera, incluyendo las tablas completas de iteraciones Newton-Raphson.
- **Caso de comprobación automático** contra los valores de referencia de la
  Tabla 8 del documento del proyecto.

---

## Entradas del usuario

| Símbolo | Descripción | Unidad | Defecto |
| ------- | ----------- | ------ | ------- |
| P₀ | Presión total de remanso en la entrada | kPa | 1 400 |
| P_salida | Presión estática de descarga | kPa | 101.325 |
| T₀ | Temperatura de remanso en la entrada | K | 1 200 |
| N | Número de puntos de discretización | — | 12 986 |
| F | Empuje del motor en crucero | lbf | 27 300 |
| v | Velocidad de crucero del avión | km/h | 850 |
| P_muestra | Presión estática del punto de análisis | kPa | 170 |

---

## Constantes internas del aire

El programa usa las siguientes constantes fijas para aire seco; no son
parámetros de entrada del usuario.

### Propiedades termodinámicas generales

| Constante | Símbolo | Valor | Unidad |
| --------- | ------- | ----- | ------ |
| Razón de calores específicos | γ | 1.4 | — |
| Calor específico a presión constante | cp | 1 005 | J/(kg·K) |
| Constante específica del aire | R | 287 | J/(kg·K) |
| Constante universal de los gases | Rᵤ | 8.314 | J/(mol·K) |
| Masa molar del aire | M | 0.02897 | kg/mol |

### Constantes de Van der Waals para el aire

| Constante | Símbolo | Valor | Unidad |
| --------- | ------- | ----- | ------ |
| Término de atracción intermolecular | a | 0.13580 | Pa·m⁶/mol² |
| Volumen molar de las moléculas | b | 3.6525 × 10⁻⁵ | m³/mol |

### Constantes de Beattie-Bridgeman para el aire

| Constante | Símbolo | Valor |
| --------- | ------- | ----- |
| A₀ | — | 0.1318441 |
| a | — | 0.00001931 |
| B₀ | — | 0.00004611 |
| b | — | −0.000001101 |
| c | — | 43.4 |

### Parámetros de Newton-Raphson

| Parámetro | Valor |
| --------- | ----- |
| Tolerancia de convergencia | 1 × 10⁻¹² |
| Máximo de iteraciones | 100 |

---

## Fundamento del gasto másico estimado

El gasto másico se estima a partir de la segunda ley de Newton para un sistema
de propulsión a reacción en vuelo horizontal constante:

```math
ṁ ≈ F / v
```

donde F es el empuje del motor en newtons y v es la velocidad del avión en m/s.

> ⚠️ **Advertencia:** Esta es una estimación académica simplificada y **no
> sustituye el balance completo de cantidad de movimiento** de una tobera
> real, que requiere considerar las velocidades de entrada y salida del gas,
> la presión de descarga y el gasto de combustible.

---

## Modelos de densidad

### Gas ideal

```math
ρ_ideal = P / (R · T)
```

Caso límite a presiones moderadas. Válido cuando las fuerzas intermoleculares
y el volumen propio de las moléculas son despreciables.

### Van der Waals

```math
(P + a · ρₘ²)(1/ρₘ − b) = Rᵤ T
```

Corrige el comportamiento ideal incluyendo atracción intermolecular (término `a`)
y volumen excluido (término `b`). La densidad molar ρₘ se obtiene resolviendo
la ecuación implícita con Newton-Raphson usando la derivada analítica.

### Beattie-Bridgeman

Ecuación empírica de cinco parámetros con mayor precisión en un rango amplio
de presiones y temperaturas. La densidad molar ρₘ se obtiene numéricamente
mediante Newton-Raphson con derivada central por diferencias finitas.

### Newton-Raphson

Para los modelos de Van der Waals y Beattie-Bridgeman la densidad no puede
despejarse explícitamente. El método de Newton-Raphson itera hasta que el
residuo de la ecuación de estado es menor que la tolerancia establecida,
partiendo de la densidad ideal como valor inicial.

---

## Modelo físico — secuencia de cálculo

En cada punto del rango de presiones se calculan las siguientes variables:

| Paso | Variable | Fórmula |
| ---- | -------- | ------- |
| 1 | Número de Mach M | `M = √{ (2/(γ−1)) · [(P₀/P)^((γ−1)/γ) − 1] }` |
| 2 | Temperatura estática T | `T = T₀ / [1 + (γ−1)/2 · M²]` |
| 3 | Velocidad del sonido a | `a = √(γ R T)` |
| 4 | Velocidad del flujo V | `V = √[2γR(T₀ − T) / (γ−1)]` |
| 5 | Densidad ρ (tres modelos) | gas ideal / Van der Waals / Beattie-Bridgeman |
| 6 | Área transversal A | `A = ṁ / (ρ V)` por cada modelo |
| 7 | Radio equivalente R | `R = √(A / π)` por cada modelo |

---

## Variables calculadas

| Variable | Unidad | Modelos |
| -------- | ------ | ------- |
| Presión estática | kPa | — |
| Temperatura estática | K | — |
| Velocidad del sonido | m/s | — |
| Velocidad del flujo | m/s | — |
| Número de Mach | — | — |
| Densidad | kg/m³ | ideal, Van der Waals, Beattie-Bridgeman |
| Área transversal | m² | ideal, Van der Waals, Beattie-Bridgeman |
| Radio equivalente | m | ideal, Van der Waals, Beattie-Bridgeman |
| Desviación densidad VdW | % | respecto al gas ideal |
| Desviación densidad BB | % | respecto al gas ideal |

> El punto de remanso (P = P₀, M = 0, V = 0) no tiene velocidad definida;
> área y radio se reportan como `NaN` en esa fila.

---

## Gráficas disponibles

### Perfil termodinámico

- Presión estática vs Temperatura estática
- Presión estática vs Velocidad del flujo
- Presión estática vs Número de Mach
- Presión estática vs Densidad ideal

### Geometría equivalente

- Presión estática vs Área ideal
- Presión estática vs Radio ideal
- Área vs Mach (los tres modelos)
- Radio vs Mach (los tres modelos)
- **Visualización 3D idealizada** — superficie de revolución construida a
  partir del radio ideal calculado (48 ángulos de barrido, coloreada por presión).
  No representa un modelo CAD real de la tobera.

### Comparación de modelos

- Densidad vs Presión (los tres modelos en una sola gráfica)
- Desviación porcentual de densidad VdW y BB respecto al ideal
- Área vs Presión (los tres modelos)
- Radio vs Presión (los tres modelos)

### Comparación normalizada

Todas las variables normalizadas al rango [0, 1] (12 trazas) para comparar
tendencias independientemente de sus unidades.

---

## Punto de muestra

La pestaña **Punto de muestra** permite inspeccionar en detalle una rebanada
específica de la tobera seleccionando una presión objetivo. El programa
localiza la fila del DataFrame cuya presión sea más cercana al valor indicado
y muestra:

- **Métricas del punto:** presión real, temperatura estática, velocidad, Mach.
- **Comparación de modelos:** densidades, áreas, radios y desviaciones de los
  tres modelos en esa sección.
- **Tablas de iteraciones Newton-Raphson** para Van der Waals y Beattie-Bridgeman:
  valor de ρₘ en cada iteración, residuo f(ρₘ), derivada y error.

---

## Caso de comprobación

La pestaña **Punto de muestra** incluye un verificador automático que compara
los resultados calculados contra los valores de referencia de la Tabla 8 del
documento del proyecto.

### Parámetros del caso de referencia

| Parámetro | Valor |
| --------- | ----- |
| Presión de entrada P₀ | 220 kPa |
| Presión de salida P_salida | 101.325 kPa |
| Temperatura de entrada T₀ | 873 K |
| Empuje F | 27 300 lbf |
| Velocidad de crucero v | 850 km/h |
| Presión de muestra P_m | 170 kPa |

### Valores esperados en el punto de muestra

| Variable | Valor esperado | Tolerancia |
| -------- | -------------- | ---------- |
| Gasto másico ṁ | 514.32 kg/s | ±0.5 kg/s |
| Temperatura estática T | 811.00 K | ±1.0 K |
| Velocidad del aire V | 353.01 m/s | ±1.0 m/s |
| Número de Mach M | 0.6184 | ±0.005 |
| Densidad ideal ρ_ideal | 0.73041 kg/m³ | ±0.001 kg/m³ |
| Densidad Van der Waals ρ_VdW | 0.73011 kg/m³ | ±0.001 kg/m³ |
| Densidad Beattie-Bridgeman ρ_BB | 0.72992 kg/m³ | ±0.001 kg/m³ |

El verificador indica **OK** o **Revisar** para cada variable y muestra un
resumen de cuántas pasan la comprobación.

---

## Estructura de carpetas

```text
proyecto_turboreactor/
│
├── app.py                        # Punto de entrada — interfaz Streamlit
├── requirements.txt              # Dependencias del proyecto
├── README.md
│
├── src/
│   ├── __init__.py
│   ├── constants.py              # Constantes internas del aire y parámetros NR
│   ├── calculations.py           # Relaciones isentrópicas, tabla de resultados,
│   │                             # estimación del gasto másico
│   ├── gas_properties.py         # Modelos de densidad: ideal, VdW, BB;
│   │                             # Newton-Raphson con tablas de iteraciones
│   └── plotting.py               # Gráficas Plotly (comparativas, 3D, normalizada)
│
├── assets/
│   └── logos/                    # Logos institucionales IPN y ESIME
│
└── tests/
    ├── __init__.py
    └── test_calculations.py      # 207 pruebas unitarias
```

---

## Stack tecnológico

| Componente | Tecnología | Versión mínima |
| ---------- | ---------- | -------------- |
| Interfaz gráfica | [Streamlit](https://streamlit.io) | 1.35 |
| Cálculo numérico | [NumPy](https://numpy.org) | 1.26 |
| Tablas de resultados | [Pandas](https://pandas.pydata.org) | 2.2 |
| Gráficas interactivas | [Plotly](https://plotly.com/python) | 5.22 |
| Pruebas unitarias | [pytest](https://pytest.org) | 8.0 |
| Lenguaje | Python | 3.10+ |

---

## Instalación en macOS

### Requisitos previos — macOS

- Python 3.10 o superior (`python3 --version`)
- pip actualizado

### Pasos en macOS

```bash
# 1. Clonar o descargar el repositorio
git clone <url-del-repositorio>
cd proyecto_turboreactor

# 2. Crear entorno virtual
python3 -m venv .venv

# 3. Activar el entorno virtual
source .venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

Para desactivar el entorno cuando termines:

```bash
deactivate
```

---

## Instalación en Windows

### Requisitos previos — Windows

- Python 3.10 o superior desde [python.org](https://www.python.org/downloads/)
  (marcar **Add Python to PATH** durante la instalación)
- pip actualizado

### Pasos en PowerShell o CMD

```powershell
# 1. Clonar o descargar el repositorio
git clone <url-del-repositorio>
cd proyecto_turboreactor

# 2. Crear entorno virtual
python -m venv .venv

# 3. Activar el entorno virtual
.venv\Scripts\activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

> Si PowerShell bloquea la activación por política de ejecución, ejecutar
> primero: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Para desactivar el entorno cuando termines:

```powershell
deactivate
```

---

## Cómo ejecutar la app

Con el entorno virtual activado, desde la raíz del proyecto:

```bash
streamlit run app.py
```

Streamlit abrirá automáticamente el navegador en `http://localhost:8501`.

### Flujo de uso

1. En el **panel lateral izquierdo**, introducir los parámetros de entrada:
   - Presión total de entrada P₀ y presión de salida.
   - Temperatura total T₀.
   - Empuje del motor F [lbf] y velocidad de crucero v [km/h].
   - Número de puntos de discretización.
   - Presión de muestra P_m [kPa] para el análisis de punto específico.
2. Presionar el botón **Calcular**.
3. Navegar por las seis pestañas de resultados:
   - **Resultados principales** — métricas de resumen y tabla de primeras 20 filas.
   - **Perfil termodinámico** — gráficas de T, V, M y ρ ideal vs presión, más comparación normalizada.
   - **Geometría equivalente** — área y radio vs presión/Mach, más visualización 3D.
   - **Comparación de modelos** — densidad, desviación, área y radio para los tres modelos.
   - **Punto de muestra** — análisis detallado de la rebanada seleccionada con tablas Newton-Raphson y caso de comprobación.
   - **Exportación CSV** — vista previa y descarga del DataFrame completo.

---

## Cómo correr las pruebas

```bash
# Todas las pruebas
pytest tests/

# Con reporte detallado
pytest tests/ -v

# Filtrar por función
pytest tests/ -k "density"
pytest tests/ -k "mach"
pytest tests/ -k "beattie"
pytest tests/ -k "van_der_waals"
```

Las pruebas unitarias cubren:

- Constantes en `src/constants.py`
- Conversión de unidades y estimación de gasto másico
- Densidad ideal molar, Van der Waals y Beattie-Bridgeman
- Tablas de iteraciones Newton-Raphson
- Integración de los tres modelos en `build_results_table`
- Gráficas y funciones de geometría

---

## Cómo exportar el CSV

1. Ejecutar la app y presionar **Calcular**.
2. Ir a la pestaña **Exportación CSV**.
3. Hacer clic en **Descargar CSV completo**.
4. El archivo `turbofan_nozzle_results.csv` se guardará en la carpeta de
   descargas del navegador.

El CSV incluye columnas para los tres modelos de densidad, área y radio,
además de las desviaciones porcentuales respecto al gas ideal.

---

## Limitaciones técnicas

- **Modelo académico simplificado** — los resultados representan el límite
  teórico isentrópico; las condiciones reales siempre difieren.
- **No representa certificación aeronáutica** — no deben usarse para diseño
  operacional real, homologación ni toma de decisiones de seguridad.
- **Sin pérdidas viscosas** — no se modelan fricción en la pared ni capa
  límite; la presión total se conserva perfectamente.
- **Sin transferencia de calor** — proceso completamente adiabático; T₀ es
  constante a lo largo de toda la tobera.
- **Sin ondas de choque** — el modelo no detecta ni modela discontinuidades;
  los resultados en regímenes supersónicos fuertes pueden no ser representativos.
- **γ y cp constantes** — en esta versión no se modela la variación de
  propiedades con la temperatura (gas caloricamente imperfecto). Esto introduce
  error a temperaturas muy altas (> 1 500 K) o en presencia de disociación.
- **Visualización 3D idealizada** — la superficie de revolución es una
  representación geométrica equivalente construida a partir del radio ideal
  calculado; no representa un modelo CAD real de la tobera.
- **ṁ = F/v es una aproximación simplificada** — no sustituye el balance
  completo de cantidad de movimiento de una tobera real.
- **Flujo 1-D** — no se capturan efectos de perfil de velocidades radial,
  separación del flujo ni geometría tridimensional real.
- **Punto de entrada en reposo** — en P = P₀ el fluido está en reposo
  (M = 0, V = 0); el área y el radio se reportan como `NaN` en esa fila.

---

## Créditos académicos

| Campo | Detalle |
| ----- | ------- |
| **Proyecto** | Cálculo y análisis termodinámico de flujo compresible de aire en una tobera convergente-divergente de un turborreactor de 27,300 lbf de empuje, considerando modelos de gas ideal y gas real en condiciones de crucero |
| **Institución** | Instituto Politécnico Nacional |
| **Escuela** | ESIME Azcapotzalco |
| **Carrera** | Ingeniería Mecánica |
| **Periodo** | 2026-1 |
| **Versión** | v2.0 MVP Académico Comparativo |

### Estudiantes

| Nombre | Rol |
| ------ | --- |
| Pérez López José Raúl | Desarrollo y análisis |
| Escobedo Guerrero Oscar David | Desarrollo y análisis |

### Stack tecnológico del proyecto

Desarrollado con **Python**, **Streamlit**, **NumPy**, **Pandas** y **Plotly**.
