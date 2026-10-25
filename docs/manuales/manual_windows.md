# Manual de instalación y uso — Windows

**proyecto_turboreactor** · v2.0 MVP Académico Comparativo

Cálculo y análisis termodinámico de flujo compresible de aire en una tobera
convergente-divergente de un turborreactor de 27,300 lbf de empuje,
considerando modelos de gas ideal y gas real en condiciones de crucero.

---

## Aviso técnico

> ⚠️ **Este software implementa un modelo isentrópico simplificado.**
> Los resultados son **aproximaciones académicas** y **no deben utilizarse
> para certificación aeronáutica, diseño operacional real ni toma de
> decisiones de seguridad.**

---

## Índice

1. [Requisitos previos](#1-requisitos-previos)
2. [Instalar Python](#2-instalar-python)
3. [Instalar Git](#3-instalar-git)
4. [Instalar Visual Studio Code](#4-instalar-visual-studio-code)
5. [Clonar el repositorio](#5-clonar-el-repositorio)
6. [Abrir la carpeta en VS Code](#6-abrir-la-carpeta-en-vs-code)
7. [Crear el entorno virtual](#7-crear-el-entorno-virtual)
8. [Activar el entorno virtual en PowerShell](#8-activar-el-entorno-virtual-en-powershell)
9. [Instalar dependencias](#9-instalar-dependencias)
10. [Ejecutar la aplicación Streamlit](#10-ejecutar-la-aplicación-streamlit)
11. [Entradas de la aplicación](#11-entradas-de-la-aplicación)
12. [Pestañas de la aplicación](#12-pestañas-de-la-aplicación)
13. [Comparación de modelos de densidad](#13-comparación-de-modelos-de-densidad)
14. [Punto de muestra](#14-punto-de-muestra)
15. [Caso de comprobación](#15-caso-de-comprobación)
16. [Exportar resultados en CSV](#16-exportar-resultados-en-csv)
17. [Correr las pruebas con pytest](#17-correr-las-pruebas-con-pytest)
18. [Actualizar el proyecto con git pull](#18-actualizar-el-proyecto-con-git-pull)
19. [Problemas comunes y solución](#19-problemas-comunes-y-solución)

---

## 1. Requisitos previos

Antes de comenzar, verifica que tu equipo cumple con lo siguiente:

| Requisito | Versión mínima | Notas |
| --------- | -------------- | ----- |
| Windows | 10 (64-bit) | Windows 11 también compatible |
| Python | 3.10 | Se instala en el paso 2 |
| Git | 2.40 | Se instala en el paso 3 |
| VS Code | 1.85 | Opcional pero recomendado |
| RAM | 4 GB | 8 GB recomendado para datasets grandes |
| Espacio en disco | 1 GB libres | Para Python, dependencias y datos |

No se requiere conexión a internet durante el uso de la app, solo para la instalación inicial.

---

## 2. Instalar Python

### Descargar

1. Abre el navegador y ve a <https://www.python.org/downloads/windows/>
2. Haz clic en el botón **Download Python 3.x.x** (la versión más reciente de la rama 3.x).
3. Descarga el instalador **Windows installer (64-bit)**.

### Instalar

1. Ejecuta el archivo `.exe` descargado.
2. **Importante:** en la primera pantalla del instalador, marca la casilla
   **"Add Python 3.x to PATH"** antes de continuar.
3. Haz clic en **Install Now**.
4. Espera a que termine y haz clic en **Close**.

### Verificar la instalación

Abre PowerShell (`Win + X` → **Terminal** o **Windows PowerShell**) y ejecuta:

```powershell
python --version
```

Deberías ver algo como:

```
Python 3.12.3
```

Si el comando no se reconoce, cierra y vuelve a abrir PowerShell para que tome el PATH actualizado.

---

## 3. Instalar Git

### Descargar

1. Ve a <https://git-scm.com/download/win>
2. La descarga del instalador de 64-bit comenzará automáticamente.

### Instalar

1. Ejecuta el instalador `.exe`.
2. Acepta las opciones por defecto en cada pantalla.
3. En la pantalla **"Choosing the default editor used by Git"**, puedes seleccionar
   **Visual Studio Code** si ya lo tienes instalado, o dejar **Vim** (valor por defecto).
4. En **"Adjusting your PATH environment"**, deja seleccionada la opción
   **"Git from the command line and also from 3rd-party software"**.
5. Continúa con los valores por defecto y haz clic en **Install**.

### Verificar la instalación

```powershell
git --version
```

Resultado esperado:

```
git version 2.45.1.windows.1
```

---

## 4. Instalar Visual Studio Code

VS Code es el editor recomendado. Si prefieres otro editor, puedes omitir este paso.

### Descargar e instalar

1. Ve a <https://code.visualstudio.com/>
2. Haz clic en **Download for Windows**.
3. Ejecuta el instalador y acepta las opciones por defecto.
4. **Recomendado:** en la pantalla de tareas adicionales, marca:
   - **"Add 'Open with Code' action to Windows Explorer file context menu"**
   - **"Add 'Open with Code' action to Windows Explorer directory context menu"**
   - **"Register Code as an editor for supported file types"**

### Extensiones recomendadas

Una vez instalado VS Code, abre el panel de extensiones (`Ctrl + Shift + X`) e instala:

- **Python** (Microsoft) — soporte completo para Python
- **Pylance** (Microsoft) — autocompletado e inferencia de tipos
- **GitLens** — visualización avanzada del historial de Git

---

## 5. Clonar el repositorio

Elige una carpeta donde quieras guardar el proyecto. Por ejemplo, `C:\Proyectos`.

### Desde PowerShell

```powershell
# Crear la carpeta si no existe
New-Item -ItemType Directory -Path "C:\Proyectos" -Force

# Moverse a esa carpeta
cd C:\Proyectos

# Clonar el repositorio
git clone <url-del-repositorio>

# Entrar a la carpeta del proyecto
cd proyecto_turboreactor
```

Reemplaza `<url-del-repositorio>` con la URL real del repositorio (por ejemplo,
`https://github.com/usuario/proyecto_turboreactor.git`).

### Verificar que la descarga fue exitosa

```powershell
dir
```

Deberías ver archivos como `app.py`, `requirements.txt`, `README.md`, y las
carpetas `src/` y `tests/`.

---

## 6. Abrir la carpeta en VS Code

### Opción A — desde PowerShell

Con la terminal ya ubicada dentro de `proyecto_turboreactor`:

```powershell
code .
```

### Opción B — desde VS Code

1. Abre VS Code.
2. Menú **File** → **Open Folder…**
3. Navega a `C:\Proyectos\proyecto_turboreactor` y haz clic en **Seleccionar carpeta**.

VS Code detectará automáticamente que es un proyecto Python y puede sugerirte
instalar la extensión Python si aún no la tienes.

---

## 7. Crear el entorno virtual

Un entorno virtual aísla las dependencias del proyecto del resto del sistema,
evitando conflictos de versiones.

Desde PowerShell, **dentro de la carpeta del proyecto**:

```powershell
python -m venv .venv
```

Esto crea una carpeta oculta `.venv` dentro del proyecto con una instalación
privada de Python.

### Verificar que se creó correctamente

```powershell
dir .venv
```

Deberías ver subcarpetas como `Scripts`, `Lib` e `Include`.

---

## 8. Activar el entorno virtual en PowerShell

### Primer uso: habilitar la ejecución de scripts

Windows bloquea la ejecución de scripts por defecto. Ejecuta esto **una sola vez**:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Escribe `S` (Sí) cuando se solicite confirmación.

> Si no tienes permisos de administrador, usa en su lugar:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process Bypass
> ```
>
> Este ajuste solo aplica a la sesión actual de PowerShell.

### Activar el entorno

```powershell
.venv\Scripts\Activate.ps1
```

Sabrás que el entorno está activo porque el prompt cambiará y mostrará el prefijo
`(.venv)` al inicio:

```
(.venv) PS C:\Proyectos\proyecto_turboreactor>
```

> **Nota:** debes activar el entorno virtual **cada vez** que abras una nueva
> terminal antes de trabajar con el proyecto.

### Desactivar el entorno cuando termines

```powershell
deactivate
```

---

## 9. Instalar dependencias

Con el entorno virtual activo, actualiza pip e instala todas las bibliotecas:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

El proceso puede tardar entre 1 y 3 minutos según la velocidad de tu conexión.

### Verificar la instalación

```powershell
pip list
```

Deberías ver entre los paquetes: `streamlit`, `numpy`, `pandas`, `plotly` y `pytest`.

---

## 10. Ejecutar la aplicación Streamlit

Con el entorno virtual activo y dentro de la carpeta del proyecto:

```powershell
streamlit run app.py
```

Verás en la terminal una salida similar a:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

La app se abrirá automáticamente en tu navegador por defecto.
Si no se abre sola, consulta la sección [19. Problemas comunes](#19-problemas-comunes-y-solución).

Para **detener** la aplicación, presiona `Ctrl + C` en la terminal.

---

## 11. Entradas de la aplicación

Una vez en el navegador, el **panel lateral izquierdo** muestra los parámetros
de entrada. Ingresa los valores y presiona el botón **Calcular**.

### Rango de presión

| Parámetro | Descripción | Unidad | Valor por defecto |
| --------- | ----------- | ------ | ----------------- |
| Presión total de entrada P₀ | Presión de remanso aguas arriba | kPa | 1 400 |
| Presión estática de salida | Presión de descarga o contrapresión | kPa | 101.325 |
| Número de puntos | Puntos de discretización del rango | — | 12 986 |
| Presión de muestra | Presión del punto de análisis detallado | kPa | 170 |

### Condiciones de flujo

| Parámetro | Descripción | Unidad | Valor por defecto |
| --------- | ----------- | ------ | ----------------- |
| Temperatura total T₀ | Temperatura de remanso en la entrada | K | 1 200 |
| Empuje del motor F | Empuje en crucero por motor | lbf | 27 300 |
| Velocidad de crucero v | Velocidad del avión en crucero | km/h | 850 |

> El gasto másico **no se ingresa directamente**. El programa lo estima como
> ṁ = F/v a partir del empuje y la velocidad de crucero.

### Propiedades del gas

γ = 1.4 y R = 287 J/(kg·K) se usan automáticamente como constantes internas
del aire seco. No son parámetros configurables en esta versión.

> **Importante:** usa el **punto decimal** (`.`) para números decimales, nunca
> la coma. Ejemplo correcto: `101.325`, no `101,325`.

---

## 12. Pestañas de la aplicación

Después de presionar **Calcular**, los resultados se organizan en seis pestañas:

| Pestaña | Contenido |
| ------- | --------- |
| **Resultados principales** | Métricas de resumen (gasto másico, Mach, velocidad, densidad, área, radio) y tabla de primeras 20 filas. |
| **Perfil termodinámico** | Gráficas de temperatura, velocidad, Mach y densidad ideal vs presión; comparación normalizada de 12 variables. |
| **Geometría equivalente** | Área y radio vs presión, área y radio vs Mach para los tres modelos, y visualización 3D idealizada de la tobera. |
| **Comparación de modelos** | Densidad, desviación porcentual, área y radio comparados entre gas ideal, Van der Waals y Beattie-Bridgeman. |
| **Punto de muestra** | Análisis detallado de la rebanada seleccionada: métricas, tabla de modelos, tablas Newton-Raphson y caso de comprobación. |
| **Exportación CSV** | Vista previa del DataFrame y botón de descarga del CSV completo. |

### Resultados principales — métricas de resumen

| Métrica | Descripción |
| ------- | ----------- |
| Gasto másico estimado [kg/s] | Calculado como ṁ = F/v a partir de los valores ingresados. |
| Mach máximo | Número de Mach más alto alcanzado en el rango calculado. |
| Velocidad máxima [m/s] | Velocidad axial máxima del flujo. |
| Densidad inicial [kg/m³] | Densidad ideal en el punto de remanso (P₀). |
| Área final [m²] | Área transversal en la sección de salida (modelo ideal). |
| Radio final [m] | Radio equivalente en la sección de salida (modelo ideal). |

---

## 13. Comparación de modelos de densidad

La pestaña **Comparación de modelos** muestra las diferencias entre los tres
modelos de ecuación de estado implementados:

### Gas ideal

```
ρ_ideal = P / (R · T)
```

Caso de referencia. Válido a presiones moderadas y temperaturas altas donde
las fuerzas intermoleculares son despreciables.

### Van der Waals

Corrige el gas ideal con un término de atracción intermolecular (a) y un
volumen excluido (b). La densidad se calcula por Newton-Raphson.

### Beattie-Bridgeman

Ecuación empírica de cinco parámetros con mayor precisión en un rango amplio
de condiciones. La densidad también se obtiene por Newton-Raphson.

### Desviación porcentual

La aplicación calcula la desviación de cada modelo respecto al gas ideal:

```
desviación [%] = (ρ_modelo − ρ_ideal) / ρ_ideal × 100
```

Una desviación pequeña indica que el gas ideal es una buena aproximación en
ese punto. Desviaciones mayores señalan regiones donde el comportamiento real
difiere del ideal.

---

## 14. Punto de muestra

La pestaña **Punto de muestra** permite inspeccionar en detalle una rebanada
específica de la tobera.

### Cómo seleccionar el punto

1. En el panel lateral, ajusta el campo **Presión de muestra [kPa]**.
   El valor debe estar entre la presión de salida y la presión de entrada.
2. Presiona **Calcular**.
3. La app localiza la fila cuya presión sea más cercana al valor indicado.

### Información mostrada

- **Métricas del punto:** presión real encontrada, temperatura estática,
  velocidad y número de Mach.
- **Tabla comparativa:** densidad, área y radio calculados con los tres modelos,
  más las desviaciones porcentuales.
- **Tablas de iteraciones Newton-Raphson:** para Van der Waals y Beattie-Bridgeman,
  se muestra cada iteración con el valor de ρₘ, el residuo f(ρₘ), la derivada
  y el error de convergencia.

---

## 15. Caso de comprobación

La pestaña **Punto de muestra** incluye una sección de verificación automática
contra los valores de referencia de la Tabla 8 del documento del proyecto.

### Parámetros del caso de referencia

Para activar la verificación, configura exactamente estos valores en el panel lateral:

| Parámetro | Valor |
| --------- | ----- |
| Presión de entrada P₀ | 220 kPa |
| Presión de salida | 101.325 kPa |
| Temperatura de entrada T₀ | 873 K |
| Empuje F | 27 300 lbf |
| Velocidad de crucero v | 850 km/h |
| Presión de muestra | 170 kPa |

### Valores esperados

| Variable | Valor esperado |
| -------- | -------------- |
| Gasto másico ṁ | 514.32 kg/s |
| Temperatura estática T | 811.00 K |
| Velocidad del aire V | 353.01 m/s |
| Número de Mach M | 0.6184 |
| Densidad ideal ρ_ideal | 0.73041 kg/m³ |
| Densidad Van der Waals ρ_VdW | 0.73011 kg/m³ |
| Densidad Beattie-Bridgeman ρ_BB | 0.72992 kg/m³ |

Si los parámetros no coinciden con el caso de referencia, la app mostrará un
aviso indicando los valores correctos. Al coincidir, muestra una tabla con el
estado (**OK** / **Revisar**) para cada variable.

> Si los parámetros actuales no coinciden, la app mostrará el mensaje:
> "Para ejecutar esta validación, use los parámetros de referencia indicados arriba."

---

## 16. Exportar resultados en CSV

1. Ejecuta la app y presiona **Calcular**.
2. Ve a la pestaña **Exportación CSV**.
3. Haz clic en el botón **Descargar CSV completo**.
4. El archivo `turbofan_nozzle_results.csv` se guardará en `C:\Users\<tu_usuario>\Downloads`.

### Columnas del archivo exportado (selección principal)

| Columna | Descripción | Unidad |
| ------- | ----------- | ------ |
| `pressure_kpa` | Presión estática local | kPa |
| `static_temperature_k` | Temperatura estática | K |
| `velocity_m_s` | Velocidad del flujo | m/s |
| `mach_number` | Número de Mach local | — |
| `density_ideal_kg_m3` | Densidad — modelo gas ideal | kg/m³ |
| `density_vdw_kg_m3` | Densidad — Van der Waals | kg/m³ |
| `density_bb_kg_m3` | Densidad — Beattie-Bridgeman | kg/m³ |
| `flow_area_ideal_m2` | Área transversal — gas ideal | m² |
| `flow_area_vdw_m2` | Área transversal — Van der Waals | m² |
| `flow_area_bb_m2` | Área transversal — Beattie-Bridgeman | m² |
| `radius_ideal_m` | Radio equivalente — gas ideal | m |
| `radius_vdw_m` | Radio equivalente — Van der Waals | m |
| `radius_bb_m` | Radio equivalente — Beattie-Bridgeman | m |
| `vdw_density_deviation_percent` | Desviación densidad VdW vs ideal | % |
| `bb_density_deviation_percent` | Desviación densidad BB vs ideal | % |

> La primera fila (punto de remanso, M = 0) tiene área y radio = `NaN` en
> todos los modelos porque la velocidad es cero y el área es indefinida.

### Abrir el CSV en Excel

1. Abre Excel.
2. **Datos** → **Obtener datos** → **Desde archivo** → **Desde texto o CSV**.
3. Selecciona el archivo descargado.
4. Verifica que el delimitador sea **coma** y haz clic en **Cargar**.

---

## 17. Correr las pruebas con pytest

Las pruebas unitarias verifican que todas las funciones de cálculo producen
resultados correctos.

Con el entorno virtual activo:

```powershell
# Ejecutar todas las pruebas
pytest tests/

# Ejecutar con detalle (nombre de cada prueba)
pytest tests/ -v

# Filtrar por función o modelo
pytest tests/ -k "density"
pytest tests/ -k "mach"
pytest tests/ -k "beattie"
pytest tests/ -k "van_der_waals"
pytest tests/ -k "mass_flow"
```

### Resultado esperado

```
========================= test session starts ==========================
platform win32 -- Python 3.12.3, pytest-8.x.x
collected 207 items

tests/test_calculations.py ............................  [100%]

========================== 207 passed in X.XXs ==========================
```

---

## 18. Actualizar el proyecto con git pull

Cuando el repositorio tenga cambios nuevos, actualiza tu copia local con:

```powershell
# Asegúrate de estar en la carpeta del proyecto
cd C:\Proyectos\proyecto_turboreactor

# Descargar e integrar los cambios del repositorio remoto
git pull
```

### Después de actualizar

Si se agregaron nuevas dependencias, vuelve a instalarlas:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Verifica que todo sigue funcionando:

```powershell
pytest tests/ -v
```

---

## 19. Problemas comunes y solución

### El entorno virtual no se activa

**Síntoma**

```
.venv\Scripts\Activate.ps1 : No se puede cargar el archivo porque la ejecución
de scripts está deshabilitada en este sistema.
```

**Solución**

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Si no tienes permisos de administrador, usa solo para la sesión actual:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

---

### `python` no se reconoce como comando

**Síntoma**

```
python : El término 'python' no se reconoce...
```

**Solución**

1. Abre el instalador de Python de nuevo y elige **Modify**.
2. Avanza hasta **Advanced Options** y marca **"Add Python to environment variables"**.
3. Haz clic en **Install** y reinicia PowerShell.

Alternativamente, usa `py` en lugar de `python`:

```powershell
py --version
py -m venv .venv
```

---

### Faltan dependencias — `ModuleNotFoundError`

**Síntoma**

```
ModuleNotFoundError: No module named 'streamlit'
```

**Causa**

Las dependencias no están instaladas en el entorno activo o el entorno no está activado.

**Solución**

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Verifica que el prompt muestre el prefijo `(.venv)` antes de ejecutar cualquier
comando del proyecto.

---

### El puerto 8501 ya está en uso

**Síntoma**

```
OSError: [Errno 98] Address already in use
```

**Solución**

Usa un puerto diferente:

```powershell
streamlit run app.py --server.port 8502
```

Luego abre `http://localhost:8502` en el navegador.

---

### La app no abre el navegador automáticamente

**Solución**

Abre manualmente el navegador (Chrome, Edge o Firefox) y navega a:

```
http://localhost:8501
```

---

### Error por usar coma decimal en lugar de punto decimal

**Síntoma**

La app muestra un error de validación al ingresar un valor como `101,325`.

**Causa**

Los campos numéricos de Streamlit usan el **punto** como separador decimal,
independientemente de la configuración regional de Windows.

**Solución**

Usa siempre el punto decimal al ingresar valores:

| Incorrecto | Correcto |
| ---------- | -------- |
| `101,325` | `101.325` |
| `1.400,0` | `1400.0` |
| `0,001` | `0.001` |

---

### `pytest` no encuentra los módulos de `src/`

**Síntoma**

```
ModuleNotFoundError: No module named 'src'
```

**Solución**

Asegúrate de estar en la carpeta raíz antes de ejecutar pytest:

```powershell
cd C:\Proyectos\proyecto_turboreactor
pytest tests/ -v
```

---

### `git pull` devuelve conflictos

**Síntoma**

```
CONFLICT (content): Merge conflict in archivo.py
```

**Solución**

Si no tienes cambios locales propios que quieras conservar:

```powershell
git fetch origin
git reset --hard origin/main
```

> **Advertencia:** este comando descarta todos tus cambios locales no
> confirmados. Úsalo solo si estás seguro de que no perderás trabajo importante.

Si tienes cambios que quieres conservar, consulta con el responsable del
proyecto antes de resolver el conflicto.

---

## Créditos

| Campo | Detalle |
| ----- | ------- |
| **Institución** | Instituto Politécnico Nacional |
| **Escuela** | ESIME Azcapotzalco |
| **Carrera** | Ingeniería Mecánica |
| **Periodo** | 2026-1 |
| **Versión** | v2.0 MVP Académico Comparativo |

| Nombre | Rol |
| ------ | --- |
| Pérez López José Raúl | Desarrollo y análisis |
| Escobedo Guerrero Oscar David | Desarrollo y análisis |
