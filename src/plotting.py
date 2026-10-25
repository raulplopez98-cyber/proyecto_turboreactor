"""Funciones de visualización para los resultados del análisis de toberas.

Proporciona gráficas de perfiles axiales (Mach, presión, temperatura) y
resúmenes del plano de salida. Las funciones basadas en Matplotlib devuelven
objetos Figure para uso en entornos de escritorio o exportación; las basadas
en Plotly están diseñadas para uso interactivo en Streamlit.
"""

from typing import Optional
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from matplotlib.figure import Figure

from src.calculations import NozzleResults


def plot_mach_profile(
    x: np.ndarray,
    mach: np.ndarray,
    title: str = "Mach Number Profile",
) -> Figure:
    """Grafica el perfil axial del número de Mach a lo largo de la tobera.

    El número de Mach aumenta monótonamente en una expansión isentrópica:
    en la garganta alcanza M = 1 y en la tobera divergente supera la unidad
    si el flujo está ahogado y la contrapresión es suficientemente baja.

    Parámetros
    ----------
    x : np.ndarray
        Posiciones axiales a lo largo de la tobera [m].
    mach : np.ndarray
        Número de Mach M en cada posición (adimensional).
        Misma longitud que `x`.
    title : str
        Título de la gráfica.

    Retorna
    -------
    Figure
        Figura de Matplotlib lista para mostrar o exportar.
    """
    pass


def plot_pressure_profile(
    x: np.ndarray,
    pressure: np.ndarray,
    P_amb: Optional[float] = None,
    title: str = "Static Pressure Profile",
) -> Figure:
    """Grafica el perfil axial de presión estática a lo largo de la tobera.

    En flujo isentrópico subsónico la presión disminuye al disminuir el área.
    Si se proporciona P_amb se añade una línea horizontal de referencia, útil
    para visualizar el grado de sobre- o sub-expansión en la salida.

    Parámetros
    ----------
    x : np.ndarray
        Posiciones axiales a lo largo de la tobera [m].
    pressure : np.ndarray
        Presión estática P en cada posición [Pa].
        Misma longitud que `x`.
    P_amb : float, opcional
        Presión ambiente de referencia [Pa]. Si se proporciona, se traza
        como línea horizontal discontinua.
    title : str
        Título de la gráfica.

    Retorna
    -------
    Figure
        Figura de Matplotlib lista para mostrar o exportar.
    """
    pass


def plot_temperature_profile(
    x: np.ndarray,
    temperature: np.ndarray,
    title: str = "Static Temperature Profile",
) -> Figure:
    """Grafica el perfil axial de temperatura estática a lo largo de la tobera.

    La temperatura estática disminuye conforme el gas se acelera, dado que
    la entalpía de remanso se conserva (proceso adiabático) y la energía
    cinética aumenta a expensas de la entalpía estática.

    Parámetros
    ----------
    x : np.ndarray
        Posiciones axiales a lo largo de la tobera [m].
    temperature : np.ndarray
        Temperatura estática T en cada posición [K].
        Misma longitud que `x`.
    title : str
        Título de la gráfica.

    Retorna
    -------
    Figure
        Figura de Matplotlib lista para mostrar o exportar.
    """
    pass


def create_line_chart(
    df,
    x_column: str,
    y_column: str,
    title: str,
    y_axis_title: str,
) -> go.Figure:
    """Crea una gráfica de línea interactiva con Plotly a partir de un DataFrame.

    Diseñada para mostrar perfiles termodinámicos en la interfaz Streamlit.
    El eje x se etiqueta con el nombre de la columna; el eje y usa el título
    descriptivo proporcionado para mayor claridad técnica.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame que contiene los datos a graficar. Debe incluir las
        columnas `x_column` e `y_column`.
    x_column : str
        Nombre de la columna del DataFrame para el eje x.
        Debe existir en `df`.
    y_column : str
        Nombre de la columna del DataFrame para el eje y.
        Debe existir en `df`.
    title : str
        Título de la gráfica (aparece en la parte superior).
    y_axis_title : str
        Etiqueta descriptiva del eje y, incluyendo unidades cuando aplique.
        Ejemplo: "Velocidad [m/s]", "Número de Mach [ ]".

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly lista para renderizar con
        `st.plotly_chart`.

    Excepciones
    -----------
    ValueError
        Si `x_column` o `y_column` no se encuentran en las columnas de `df`.
    """
    if x_column not in df.columns:
        raise ValueError(f"Column '{x_column}' not found in DataFrame.")
    if y_column not in df.columns:
        raise ValueError(f"Column '{y_column}' not found in DataFrame.")

    fig = px.line(df, x=x_column, y=y_column, title=title)
    fig.update_layout(xaxis_title=x_column, yaxis_title=y_axis_title)
    return fig


def create_multi_line_chart(
    df,
    x_column: str,
    y_columns: list,
    title: str,
    y_axis_title: str,
    labels: dict = None,
) -> go.Figure:
    """Crea una gráfica de líneas múltiples interactiva con Plotly.

    Genera una traza por cada columna indicada en `y_columns`, usando el mismo
    eje x. Útil para comparar varios modelos o propiedades en la misma escala.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame con los datos. Debe contener `x_column` y todas las columnas
        de `y_columns`.
    x_column : str
        Nombre de la columna para el eje x.
    y_columns : list[str]
        Nombres de las columnas a trazar, una línea por columna.
    title : str
        Título de la gráfica.
    y_axis_title : str
        Etiqueta del eje y con unidades cuando aplique.
    labels : dict[str, str] | None
        Mapeo opcional de nombre_columna → etiqueta legible para la leyenda.
        Si es None se usan los nombres de columna directamente.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly lista para renderizar.

    Excepciones
    -----------
    ValueError
        Si `x_column` o alguna columna de `y_columns` no existe en `df`.
    """
    if x_column not in df.columns:
        raise ValueError(f"Columna '{x_column}' no encontrada en el DataFrame.")
    for col in y_columns:
        if col not in df.columns:
            raise ValueError(f"Columna '{col}' no encontrada en el DataFrame.")

    _labels = labels or {}
    fig = go.Figure()

    for col in y_columns:
        fig.add_trace(go.Scatter(
            x=df[x_column],
            y=df[col],
            mode="lines",
            name=_labels.get(col, col),
        ))

    fig.update_layout(
        title=title,
        xaxis_title=x_column,
        yaxis_title=y_axis_title,
        legend_title="Modelo",
    )
    return fig


def create_density_comparison_chart(df) -> go.Figure:
    """Compara las densidades calculadas por los tres modelos de ecuación de estado.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="pressure_kpa",
        y_columns=["density_ideal_kg_m3", "density_vdw_kg_m3", "density_bb_kg_m3"],
        title="Comparación de densidades por modelo",
        y_axis_title="Densidad [kg/m³]",
        labels={
            "density_ideal_kg_m3": "Gas ideal",
            "density_vdw_kg_m3":   "Van der Waals",
            "density_bb_kg_m3":    "Beattie-Bridgeman",
        },
    )


def create_density_deviation_chart(df) -> go.Figure:
    """Grafica la desviación porcentual de VdW y BB respecto al gas ideal.

    Permite evaluar si la aproximación de gas ideal es suficientemente precisa
    para el rango de presiones y temperaturas analizado.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="pressure_kpa",
        y_columns=["vdw_density_deviation_percent", "bb_density_deviation_percent"],
        title="Desviación porcentual respecto al gas ideal",
        y_axis_title="Desviación [%]",
        labels={
            "vdw_density_deviation_percent": "Van der Waals",
            "bb_density_deviation_percent":  "Beattie-Bridgeman",
        },
    )


def create_area_comparison_chart(df) -> go.Figure:
    """Compara las áreas de flujo calculadas por los tres modelos de densidad.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="pressure_kpa",
        y_columns=["flow_area_ideal_m2", "flow_area_vdw_m2", "flow_area_bb_m2"],
        title="Comparación de áreas de flujo por modelo",
        y_axis_title="Área [m²]",
        labels={
            "flow_area_ideal_m2": "Gas ideal",
            "flow_area_vdw_m2":   "Van der Waals",
            "flow_area_bb_m2":    "Beattie-Bridgeman",
        },
    )


def create_radius_comparison_chart(df) -> go.Figure:
    """Compara los radios equivalentes calculados por los tres modelos de densidad.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="pressure_kpa",
        y_columns=["radius_ideal_m", "radius_vdw_m", "radius_bb_m"],
        title="Comparación de radios equivalentes por modelo",
        y_axis_title="Radio equivalente [m]",
        labels={
            "radius_ideal_m": "Gas ideal",
            "radius_vdw_m":   "Van der Waals",
            "radius_bb_m":    "Beattie-Bridgeman",
        },
    )


def create_area_vs_mach_chart(df) -> go.Figure:
    """Grafica el área de flujo ideal en función del número de Mach.

    Muestra la relación área-Mach característica de la tobera convergente-divergente:
    el área decrece hasta M = 1 en la garganta y crece en la sección divergente.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="mach_number",
        y_columns=["flow_area_ideal_m2"],
        title="Área ideal vs número Mach",
        y_axis_title="Área ideal [m²]",
        labels={"flow_area_ideal_m2": "Gas ideal"},
    )


def create_radius_vs_mach_chart(df) -> go.Figure:
    """Grafica el radio equivalente ideal en función del número de Mach.

    Muestra el perfil geométrico de la tobera: radio mínimo en la garganta (M = 1)
    y expansión progresiva en la sección divergente.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly.
    """
    return create_multi_line_chart(
        df,
        x_column="mach_number",
        y_columns=["radius_ideal_m"],
        title="Radio ideal vs número Mach",
        y_axis_title="Radio ideal [m]",
        labels={"radius_ideal_m": "Gas ideal"},
    )


def create_normalized_comparison_chart(df) -> go.Figure:
    """Grafica todas las propiedades termodinámicas principales normalizadas en un solo eje.

    Dado que cada variable tiene unidades distintas (K, m/s, kg/m³, m²),
    no es posible compararlas directamente en la misma escala. Esta función
    normaliza cada columna al rango [0, 1] usando min-max antes de graficarla,
    lo que permite visualizar y comparar tendencias y correlaciones entre
    propiedades a lo largo del rango de presiones.

    Normalización aplicada por columna
    ------------------------------------
    normalized = (valor - mín) / (máx - mín)

    Si máx == mín (columna constante), el valor normalizado se fija en 0
    para evitar división entre cero.

    Columnas graficadas
    -------------------
    - static_temperature_k  — temperatura estática T [K]
    - velocity_m_s          — velocidad del flujo V [m/s]
    - mach_number           — número de Mach M (adimensional)
    - density_kg_m3         — densidad ρ [kg/m³]
    - flow_area_m2          — área transversal A [m²]
    - radius_m              — radio equivalente R [m]

    Eje x: presión estática local pressure_kpa [kPa].
    Eje y: valor normalizado entre 0 y 1 (sin unidades).

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`. Debe contener las
        columnas listadas arriba y la columna `pressure_kpa`.

    Retorna
    -------
    go.Figure
        Figura interactiva de Plotly con una traza por cada propiedad.
    """
    # Se usan los nombres explícitos de modelo para evitar duplicar los alias
    # (density_kg_m3, flow_area_m2, radius_m apuntan a los mismos datos que *_ideal_*).
    columns = [
        "static_temperature_k",
        "velocity_m_s",
        "mach_number",
        "density_ideal_kg_m3",
        "density_vdw_kg_m3",
        "density_bb_kg_m3",
        "flow_area_ideal_m2",
        "flow_area_vdw_m2",
        "flow_area_bb_m2",
        "radius_ideal_m",
        "radius_vdw_m",
        "radius_bb_m",
    ]

    # Nombres legibles para la leyenda
    _labels = {
        "static_temperature_k":  "T estática [K]",
        "velocity_m_s":          "Velocidad [m/s]",
        "mach_number":           "Mach",
        "density_ideal_kg_m3":   "Densidad ideal",
        "density_vdw_kg_m3":     "Densidad VdW",
        "density_bb_kg_m3":      "Densidad BB",
        "flow_area_ideal_m2":    "Área ideal",
        "flow_area_vdw_m2":      "Área VdW",
        "flow_area_bb_m2":       "Área BB",
        "radius_ideal_m":        "Radio ideal",
        "radius_vdw_m":          "Radio VdW",
        "radius_bb_m":           "Radio BB",
    }

    fig = go.Figure()

    for col in columns:
        if col not in df.columns:
            continue
        series = df[col].copy()
        col_min = series.min()
        col_max = series.max()

        # Normalización min-max; columna constante queda en 0 para evitar NaN
        if col_max == col_min:
            normalized = series * 0.0
        else:
            normalized = (series - col_min) / (col_max - col_min)

        fig.add_trace(go.Scatter(
            x=df["pressure_kpa"],
            y=normalized,
            mode="lines",
            name=_labels.get(col, col),
        ))

    fig.update_layout(
        title="Comparación normalizada de propiedades termodinámicas",
        xaxis_title="Presión [kPa]",
        yaxis_title="Valor normalizado (0 a 1)",
        legend_title="Propiedad",
    )

    return fig


def create_nozzle_3d_surface_chart(df) -> go.Figure:
    """Crea una visualización 3D idealizada de la tobera como superficie de revolución.

    Construye una geometría equivalente a partir del radio ideal calculado con la
    ecuación de continuidad y la suposición de sección transversal circular. El
    resultado es una superficie de revolución que representa la forma interna de
    la tobera, coloreada por presión estática local.

    Notas importantes
    -----------------
    - Esta es una geometría equivalente con fines de visualización académica.
    - No representa un modelo CAD real del motor ni la geometría externa de la tobera.
    - Utiliza la columna `radius_ideal_m`, derivada del área ideal (gas ideal molar).
    - Los puntos donde `radius_ideal_m` es NaN (punto de remanso) se excluyen.

    Construcción de la malla
    ------------------------
    Para cada posición axial normalizada x ∈ [0, 1] y ángulo θ ∈ [0, 2π]:
        X[i, j] = x[i]
        Y[i, j] = r[i] · cos(θ[j])
        Z[i, j] = r[i] · sin(θ[j])

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame producido por `build_results_table`. Debe contener las
        columnas `radius_ideal_m` y `pressure_kpa`.

    Retorna
    -------
    go.Figure
        Figura interactiva 3D de Plotly lista para renderizar.

    Excepciones
    -----------
    ValueError
        Si las columnas requeridas no existen en el DataFrame.
    """
    if "radius_ideal_m" not in df.columns:
        raise ValueError("Columna 'radius_ideal_m' no encontrada en el DataFrame.")
    if "pressure_kpa" not in df.columns:
        raise ValueError("Columna 'pressure_kpa' no encontrada en el DataFrame.")

    # Filtrar puntos válidos (excluye el remanso donde V=0 → radio NaN)
    valid = df[df["radius_ideal_m"].notna() & np.isfinite(df["radius_ideal_m"])].copy()
    valid = valid.reset_index(drop=True)

    n_x = len(valid)
    n_theta = 48  # resolución angular de la superficie de revolución

    # Posición axial normalizada de 0 a 1
    x_pos = np.linspace(0.0, 1.0, n_x)
    radii  = valid["radius_ideal_m"].values
    pressures = valid["pressure_kpa"].values

    # Ángulos de revolución
    theta = np.linspace(0.0, 2.0 * np.pi, n_theta)

    # Mallas 2D: dimensiones (n_x, n_theta)
    X = np.tile(x_pos[:, np.newaxis],  (1, n_theta))   # posición axial
    Y = np.outer(radii,  np.cos(theta))                 # componente Y del radio
    Z = np.outer(radii,  np.sin(theta))                 # componente Z del radio
    # Color: presión repetida por cada ángulo para mapear sobre la superficie
    C = np.tile(pressures[:, np.newaxis], (1, n_theta))

    fig = go.Figure(data=[go.Surface(
        x=X,
        y=Y,
        z=Z,
        surfacecolor=C,
        colorscale="Viridis",
        colorbar=dict(title="Presión [kPa]"),
        showscale=True,
    )])

    fig.update_layout(
        title="Visualización 3D idealizada de la tobera",
        scene=dict(
            xaxis_title="Posición normalizada",
            yaxis_title="Radio Y [m]",
            zaxis_title="Radio Z [m]",
            aspectmode="auto",
        ),
        margin=dict(l=0, r=0, t=50, b=0),
    )

    return fig


def plot_results_summary(results: NozzleResults) -> Figure:
    """Genera una figura resumen con las magnitudes clave en el plano de salida.

    Presenta en un gráfico de barras o tabla visual las propiedades más
    relevantes del análisis: Mach de salida, velocidad, temperatura, presión,
    empuje y gasto másico. Útil para reportes o comparaciones de diseños.

    Parámetros
    ----------
    results : NozzleResults
        Resultado del análisis completo producido por `analyze_nozzle`.

    Retorna
    -------
    Figure
        Figura de Matplotlib lista para mostrar o exportar.
    """
    pass
