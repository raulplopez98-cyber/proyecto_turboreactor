"""Calculadora de propiedades termodinámicas para toberas de turbofán — MVP local.

Cálculo y análisis termodinámico de flujo compresible de aire en una tobera
convergente-divergente de un turborreactor de 27,300 lbf de empuje,
considerando modelos de gas ideal y gas real en condiciones de crucero.

Institución : Instituto Politécnico Nacional
Escuela     : ESIME Azcapotzalco
Carrera     : Ingeniería Mecánica
Periodo     : 2026-1
Versión     : v1.0 MVP Académico

Estudiantes
-----------
- Pérez López José Raúl
- Escobedo Guerrero Oscar David

Modelo físico
-------------
- Flujo isentrópico 1-D estacionario.
- Gas caloricamente perfecto (γ y R constantes).
- Mach calculado dinámicamente: M = f(P₀/P, γ), sin valor fijo de usuario.
- Temperatura estática: T = T₀ / [1 + (γ-1)/2 · M²].
- Velocidad: V = √[2γR(T₀-T)/(γ-1)].
- Densidad: ρ = P/(RT)  (ley del gas ideal).
- Área transversal: A = ṁ/(ρV)  (ecuación de continuidad).
- Radio equivalente: R = √(A/π)  (sección transversal circular equivalente).

Entradas del usuario
--------------------
- P₀ [kPa] : presión de remanso en la entrada.
- P_salida [kPa] : presión estática en la sección de salida (contrapresión).
- T₀ [K] : temperatura de remanso en la entrada.
- ṁ [kg/s] : gasto másico (constante a lo largo de la tobera).
- γ [-] : razón de calores específicos del gas.
- R [J/(kg·K)] : constante específica del gas.
- N [-] : número de puntos de discretización del rango de presiones.
"""

import pandas as pd
import streamlit as st

from src.calculations import build_results_table, estimate_mass_flow_rate
from src.constants import (
    GAMMA_AIR,
    R_AIR_J_KG_K,
    DEFAULT_THRUST_LBF,
    DEFAULT_CRUISE_SPEED_KMH,
    UNIVERSAL_GAS_CONSTANT_J_MOL_K,
    MOLAR_MASS_AIR_KG_MOL,
    VAN_DER_WAALS_A_AIR,
    VAN_DER_WAALS_B_AIR,
    BEATTIE_BRIDGEMAN_A0_AIR,
    BEATTIE_BRIDGEMAN_A_AIR,
    BEATTIE_BRIDGEMAN_B0_AIR,
    BEATTIE_BRIDGEMAN_B_AIR,
    BEATTIE_BRIDGEMAN_C_AIR,
    NEWTON_RAPHSON_TOLERANCE,
    NEWTON_RAPHSON_MAX_ITERATIONS,
)
from src.gas_properties import (
    calculate_van_der_waals_density_with_iterations,
    calculate_beattie_bridgeman_density_with_iterations,
)
from src.plotting import (
    create_line_chart,
    create_normalized_comparison_chart,
    create_density_comparison_chart,
    create_density_deviation_chart,
    create_area_comparison_chart,
    create_radius_comparison_chart,
    create_area_vs_mach_chart,
    create_radius_vs_mach_chart,
    create_nozzle_3d_surface_chart,
)

# ── Configuración de página ───────────────────────────────────────────────────

st.set_page_config(
    page_title="Análisis Toberas Turborreactor — IPN ESIME",
    page_icon="✈",
    layout="wide",
)

# ── Estilos CSS institucionales ───────────────────────────────────────────────
# Paleta sobria basada en la identidad gráfica del IPN:
#   guinda  #7B0D28   — color institucional principal
#   gris oscuro  #2C2C2C  — textos principales
#   gris medio   #555555  — textos secundarios
#   fondo neutro #F7F7F7  — tarjetas y fondos alternos

st.markdown("""
<style>
/*
 * REGLA: todos los selectores usan clases propias (.ipn-*).
 * NO se tocan: html, body, div, span, button, input, label,
 * section, [data-testid], [class*="st-"] ni ningún elemento
 * nativo de Streamlit.
 */

/* --- Header institucional -------------------------------------------------- */
.ipn-header {
    text-align: center;
    padding: 0.4rem 1.5rem;
    font-family: "Segoe UI", Arial, sans-serif;
}
.ipn-header-title {
    font-size: 1.0rem;
    font-weight: 700;
    color: #2C2C2C;
    line-height: 1.5;
    margin: 0 0 0.5rem 0;
    font-family: "Segoe UI", Arial, sans-serif;
}
.ipn-header-subtitle {
    font-size: 0.82rem;
    color: #555555;
    margin: 0;
    letter-spacing: 0.01em;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* --- Barra de identidad institucional -------------------------------------- */
.ipn-barra {
    background: linear-gradient(90deg, #7B0D28 0%, #A01830 50%, #7B0D28 100%);
    height: 4px;
    border-radius: 2px;
    margin: 0.8rem 0 1.2rem 0;
}

/* --- Tarjeta de disclaimer ------------------------------------------------- */
.ipn-disclaimer {
    background-color: #FFFDE7;
    border-left: 4px solid #F9A825;
    border-radius: 4px;
    padding: 0.75rem 1rem;
    font-size: 0.83rem;
    font-family: "Segoe UI", Arial, sans-serif;
    color: #4A4A4A;
    margin-bottom: 1.2rem;
    line-height: 1.5;
}

/* --- Tarjeta de supuestos del modelo --------------------------------------- */
.ipn-supuestos {
    background-color: #F7F7F7;
    border-left: 4px solid #7B0D28;
    border-radius: 4px;
    padding: 0.85rem 1.1rem;
    font-size: 0.83rem;
    font-family: "Segoe UI", Arial, sans-serif;
    color: #333333;
    margin-bottom: 1.2rem;
    line-height: 1.55;
}
.ipn-supuestos-titulo {
    display: block;
    margin: 0 0 0.55rem 0;
    font-size: 0.82rem;
    color: #7B0D28;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 700;
    font-family: "Segoe UI", Arial, sans-serif;
}
.ipn-supuestos ul {
    margin: 0;
    padding-left: 1.3rem;
}
.ipn-supuestos li {
    margin-bottom: 0.25rem;
}

/* --- Footer institucional -------------------------------------------------- */
.ipn-footer {
    text-align: center;
    font-size: 0.78rem;
    font-family: "Segoe UI", Arial, sans-serif;
    color: #888888;
    padding: 0.8rem 0 0.3rem 0;
    border-top: 1px solid #E0E0E0;
    margin-top: 1.5rem;
    line-height: 1.6;
}
.ipn-footer strong {
    color: #555555;
}
</style>
""", unsafe_allow_html=True)

# ── Header institucional ──────────────────────────────────────────────────────
# Disposición: logo ESIME | título del proyecto | logo IPN

col_logo_l, col_title, col_logo_r = st.columns([1, 5, 1])

with col_logo_l:
    st.image("assets/logos/esime.png", width="stretch")

with col_title:
    st.markdown("""
    <div class="ipn-header">
        <p class="ipn-header-title">
            Cálculo y análisis termodinámico de flujo compresible de aire en una tobera
            convergente-divergente de un turborreactor de 27,300&thinsp;lbf de empuje,
            considerando modelos de gas ideal y gas real en condiciones de crucero
        </p>
        <p class="ipn-header-subtitle">
            Instituto Politécnico Nacional &nbsp;·&nbsp;
            ESIME Azcapotzalco &nbsp;·&nbsp;
            Ingeniería Mecánica &nbsp;·&nbsp;
            Periodo 2026-1
        </p>
    </div>
    """, unsafe_allow_html=True)

with col_logo_r:
    st.image("assets/logos/ipn.png", width="stretch")

# Línea guinda de identidad institucional
st.markdown('<div class="ipn-barra"></div>', unsafe_allow_html=True)

# ── Disclaimer técnico ────────────────────────────────────────────────────────
# Visible siempre, antes de cualquier resultado.
st.markdown("""
<div class="ipn-disclaimer">
    ⚠️&nbsp;&nbsp;<strong>Aviso académico:</strong>
    Este software implementa un modelo isentrópico simplificado.
    Los resultados obtenidos son <strong>aproximaciones académicas</strong> y
    no deben utilizarse para certificación aeronáutica, diseño operacional real
    ni toma de decisiones de seguridad.
</div>
""", unsafe_allow_html=True)

# ── Panel lateral: parámetros de entrada ─────────────────────────────────────

with st.sidebar:
    # --- Acerca del proyecto --------------------------------------------------
    with st.expander("📋 Acerca del proyecto", expanded=False):
        st.markdown("""
**Objetivo**

Analizar el comportamiento termodinámico del flujo a lo largo de una tobera
convergente-divergente de turborreactor mediante relaciones isentrópicas
simplificadas para flujo compresible 1-D.

---

**Estudiantes**
- Pérez López José Raúl
- Escobedo Guerrero Oscar David

**Institución**
Instituto Politécnico Nacional

**Escuela**
ESIME Azcapotzalco

**Carrera**
Ingeniería Mecánica

**Periodo**
2026-1

**Versión**
v1.0 MVP Académico
        """)

    st.divider()

    # --- Rango de presiones ---------------------------------------------------
    # P₀ es la presión de remanso (condición aguas arriba).
    # P_salida es la presión estática en la descarga (contrapresión).
    # La razón P₀/P_local en cada punto determina el Mach local.
    st.header("Rango de Presión")
    inlet_pressure_kpa = st.number_input(
        "Presión total de entrada P₀ [kPa]",
        min_value=0.1, max_value=10_000.0,
        value=1400.0, step=10.0,
        help="Presión de remanso aguas arriba de la tobera.",
    )
    outlet_pressure_kpa = st.number_input(
        "Presión estática de salida [kPa]",
        min_value=0.1, max_value=10_000.0,
        value=101.325, step=1.0,
        help="Presión ambiente o de descarga.",
    )
    num_points = st.number_input(
        "Número de puntos",
        min_value=2, max_value=100_000,
        value=12986, step=1,
    )

    _default_sample = min(max(170.0, float(outlet_pressure_kpa)), float(inlet_pressure_kpa))
    sample_pressure_kpa = st.number_input(
        "Presión de muestra [kPa]",
        min_value=float(outlet_pressure_kpa),
        max_value=float(inlet_pressure_kpa),
        value=_default_sample,
        step=1.0,
        help="Presión estática del punto de análisis detallado en la pestaña 'Punto de muestra'.",
    )

    # --- Condiciones de flujo -------------------------------------------------
    # T₀ es la temperatura de remanso; se conserva a lo largo del flujo isentrópico.
    # ṁ se estima a partir del empuje y la velocidad de crucero: ṁ = F / v.
    st.header("Condiciones de Flujo")
    temperature_k = st.number_input(
        "Temperatura total de entrada T₀ [K]",
        min_value=1.0, max_value=5000.0,
        value=1200.0, step=10.0,
        help="Temperatura de remanso aguas arriba.",
    )

    st.subheader("Estimación del gasto másico")
    thrust_lbf = st.number_input(
        "Empuje del motor F [lbf]",
        min_value=0.001, max_value=200_000.0,
        value=DEFAULT_THRUST_LBF, step=100.0,
        help="Empuje en crucero por motor en libras-fuerza.",
    )
    cruise_speed_kmh = st.number_input(
        "Velocidad de crucero v [km/h]",
        min_value=0.001, max_value=5000.0,
        value=DEFAULT_CRUISE_SPEED_KMH, step=10.0,
        help="Velocidad del avión en crucero.",
    )
    st.caption(
        "El gasto másico se estima como ṁ = F/v para fines académicos. "
        "No sustituye el balance completo de cantidad de movimiento de una tobera real."
    )

    # --- Propiedades del gas --------------------------------------------------
    # Para esta versión académica se usan constantes internas del aire seco.
    # En versiones futuras se podrán seleccionar propiedades variables con T.
    st.header("Propiedades del Gas")
    st.caption(
        "Para esta versión académica se usan constantes internas del aire: "
        "k = 1.4 y R = 287 J/(kg·K)."
    )

    # Las constantes se asignan desde src.constants (no son inputs del usuario)
    gamma = GAMMA_AIR
    gas_constant = R_AIR_J_KG_K

    # Nota informativa: el Mach no es un parámetro de entrada en este modelo
    st.info(
        "El número de Mach se calcula automáticamente en cada punto "
        "mediante la relación isentrópica P₀/P.",
        icon="ℹ",
    )

    run = st.button("Calcular", type="primary", width="stretch")

# ── Supuestos del modelo ──────────────────────────────────────────────────────
# Siempre visible; contextualiza los resultados antes de que el usuario los lea.

st.markdown("""
<div class="ipn-supuestos">
    <span class="ipn-supuestos-titulo">Supuestos del modelo</span>
    <ul>
        <li><strong>Flujo compresible ideal</strong> — relaciones isentrópicas para
            flujo 1-D estacionario en tobera de sección variable.</li>
        <li><strong>Modelo isentrópico simplificado</strong> — proceso adiabático y
            sin irreversibilidades (sin fricción ni ondas de choque).</li>
        <li><strong>Gas ideal</strong> — γ y R constantes a lo largo del análisis
            (gas caloricamente perfecto).</li>
        <li><strong>Sección transversal circular equivalente</strong> — el radio se
            obtiene de R = √(A/π); aplica exclusivamente a toberas de revolución.</li>
        <li><strong>Sin pérdidas viscosas</strong> — no se modelan efectos de capa
            límite ni fricción con la pared.</li>
        <li><strong>Sin transferencia de calor</strong> — proceso completamente
            adiabático en toda la tobera.</li>
        <li><em>Los resultados tienen fines académicos y no constituyen diseño certificable.</em></li>
    </ul>
</div>
""", unsafe_allow_html=True)

# ── Área principal: resultados ────────────────────────────────────────────────

if run:
    try:
        # Estimación del gasto másico a partir del empuje y la velocidad de crucero
        mass_flow_rate = estimate_mass_flow_rate(thrust_lbf, cruise_speed_kmh)

        # Cálculo del DataFrame con todos los perfiles termodinámicos
        df = build_results_table(
            inlet_pressure_kpa=inlet_pressure_kpa,
            outlet_pressure_kpa=outlet_pressure_kpa,
            num_points=int(num_points),
            temperature_k=temperature_k,
            gas_constant=gas_constant,
            gamma=gamma,
            mass_flow_rate=mass_flow_rate,
        )

        # ── Pestañas de resultados ────────────────────────────────────────────
        tab_res, tab_termo, tab_geo, tab_models, tab_sample, tab_csv = st.tabs([
            "Resultados principales",
            "Perfil termodinámico",
            "Geometría equivalente",
            "Comparación de modelos",
            "Punto de muestra",
            "Exportación CSV",
        ])

        # ── Pestaña 1: Resultados principales ────────────────────────────────
        with tab_res:
            # Métricas de resumen
            col1, col2, col3, col4, col5, col6 = st.columns(6)
            col1.metric("Gasto másico estimado [kg/s]", f"{mass_flow_rate:.2f}")
            col2.metric("Mach máximo",              f"{df['mach_number'].max():.4f}")
            col3.metric("Velocidad máxima [m/s]",   f"{df['velocity_m_s'].max():.2f}")
            col4.metric("Densidad inicial [kg/m³]",  f"{df['density_kg_m3'].iloc[0]:.4f}")
            col5.metric("Área final [m²]",           f"{df['flow_area_m2'].iloc[-1]:.6f}")
            col6.metric("Radio final [m]",           f"{df['radius_m'].iloc[-1]:.6f}")

            st.divider()

            st.subheader("Vista previa de resultados")
            st.caption(
                "El DataFrame incluye columnas para los tres modelos de densidad "
                "(gas ideal, Van der Waals y Beattie-Bridgeman), sus áreas, radios y "
                "desviaciones porcentuales respecto al gas ideal."
            )
            st.dataframe(df.head(20), width="stretch")

        # ── Pestaña 2: Perfil termodinámico ──────────────────────────────────
        with tab_termo:
            st.subheader("Perfiles termodinámicos a lo largo de la tobera")
            st.caption(
                "Cada gráfica muestra cómo varía una propiedad conforme la presión "
                "estática disminuye (gas expandiéndose). El eje x es P [kPa]."
            )

            termo_charts = [
                ("static_temperature_k", "Temperatura estática [K]",
                 "Presión estática vs Temperatura estática"),
                ("velocity_m_s",         "Velocidad [m/s]",
                 "Presión estática vs Velocidad de flujo"),
                ("mach_number",          "Número de Mach [ ]",
                 "Presión estática vs Número de Mach (isentrópico)"),
                ("density_ideal_kg_m3",  "Densidad ideal [kg/m³]",
                 "Presión estática vs Densidad del gas (ideal)"),
            ]

            col_t1, col_t2 = st.columns(2)
            for i, (y_col, y_label, title) in enumerate(termo_charts):
                fig = create_line_chart(df, "pressure_kpa", y_col, title, y_label)
                (col_t1 if i % 2 == 0 else col_t2).plotly_chart(fig, width="stretch")

            st.subheader("Comparación normalizada de tendencias")
            st.caption(
                "Esta gráfica normaliza las variables entre 0 y 1 para comparar "
                "tendencias. Incluye los tres modelos de densidad, área y radio."
            )
            st.plotly_chart(create_normalized_comparison_chart(df), width="stretch")

        # ── Pestaña 3: Geometría equivalente ─────────────────────────────────
        with tab_geo:
            st.subheader("Geometría equivalente de la tobera")
            st.caption(
                "El área y el radio equivalente se calculan a partir de la continuidad "
                "y de una sección transversal circular idealizada."
            )

            col_g1, col_g2 = st.columns(2)
            col_g1.plotly_chart(
                create_line_chart(df, "pressure_kpa", "flow_area_ideal_m2",
                                  "Presión estática vs Área ideal", "Área [m²]"),
                width="stretch",
            )
            col_g2.plotly_chart(
                create_line_chart(df, "pressure_kpa", "radius_ideal_m",
                                  "Presión estática vs Radio ideal", "Radio equivalente [m]"),
                width="stretch",
            )
            col_g1.plotly_chart(create_area_vs_mach_chart(df),   width="stretch")
            col_g2.plotly_chart(create_radius_vs_mach_chart(df), width="stretch")

            st.subheader("Visualización 3D idealizada")
            st.caption(
                "Esta visualización reconstruye una geometría equivalente de la tobera "
                "mediante una superficie de revolución a partir del radio ideal calculado. "
                "No representa un modelo CAD real del motor."
            )
            st.plotly_chart(create_nozzle_3d_surface_chart(df), width="stretch")

        # ── Pestaña 4: Comparación de modelos ────────────────────────────────
        with tab_models:
            st.subheader("Comparación entre modelos de ecuación de estado")
            st.caption(
                "Estas gráficas comparan gas ideal, Van der Waals y Beattie-Bridgeman "
                "para evaluar la validez de la aproximación de gas ideal."
            )

            col_m1, col_m2 = st.columns(2)
            col_m1.plotly_chart(create_density_comparison_chart(df), width="stretch")
            col_m2.plotly_chart(create_density_deviation_chart(df),  width="stretch")
            col_m1.plotly_chart(create_area_comparison_chart(df),    width="stretch")
            col_m2.plotly_chart(create_radius_comparison_chart(df),  width="stretch")

        # ── Pestaña 5: Punto de muestra ──────────────────────────────────────
        with tab_sample:
            st.subheader("Análisis de punto de muestra")
            st.caption(
                "El punto de muestra permite revisar una rebanada específica del cálculo "
                "y comparar los modelos de densidad en ese punto."
            )

            # Fila más cercana a la presión de muestra solicitada
            idx_sample = (df["pressure_kpa"] - sample_pressure_kpa).abs().idxmin()
            row = df.loc[idx_sample]

            st.info("Se seleccionó la fila más cercana a la presión solicitada.")

            # Métricas principales del punto
            col_s1, col_s2, col_s3, col_s4 = st.columns(4)
            col_s1.metric("Presión real del punto [kPa]", f"{row['pressure_kpa']:.3f}")
            col_s2.metric("Temperatura estática [K]",     f"{row['static_temperature_k']:.2f}")
            col_s3.metric("Velocidad [m/s]",              f"{row['velocity_m_s']:.2f}")
            col_s4.metric("Número de Mach",               f"{row['mach_number']:.4f}")

            st.divider()

            # Tabla comparativa de los tres modelos en el punto de muestra
            st.subheader("Comparación de modelos en el punto seleccionado")
            _campos = {
                "density_ideal_kg_m3":          "Densidad ideal [kg/m³]",
                "density_vdw_kg_m3":            "Densidad Van der Waals [kg/m³]",
                "density_bb_kg_m3":             "Densidad Beattie-Bridgeman [kg/m³]",
                "flow_area_ideal_m2":           "Área ideal [m²]",
                "flow_area_vdw_m2":             "Área Van der Waals [m²]",
                "flow_area_bb_m2":              "Área Beattie-Bridgeman [m²]",
                "radius_ideal_m":               "Radio ideal [m]",
                "radius_vdw_m":                 "Radio Van der Waals [m]",
                "radius_bb_m":                  "Radio Beattie-Bridgeman [m]",
                "vdw_density_deviation_percent": "Desviación densidad VdW [%]",
                "bb_density_deviation_percent":  "Desviación densidad BB [%]",
            }
            sample_df = pd.DataFrame({
                "Variable": list(_campos.values()),
                "Valor":    [row[col] for col in _campos],
            })
            st.dataframe(sample_df, width="stretch", hide_index=True)

            st.divider()

            # ── Iteraciones Newton-Raphson ────────────────────────────────────
            st.subheader("Iteraciones Newton-Raphson")
            st.caption(
                "Newton-Raphson parte de la densidad molar ideal y corrige el valor "
                "hasta que el residuo de la ecuación de estado se vuelve suficientemente pequeño."
            )

            selected_pressure_kpa  = float(row["pressure_kpa"])
            selected_temperature_k = float(row["static_temperature_k"])

            try:
                density_vdw_sample, vdw_iterations = calculate_van_der_waals_density_with_iterations(
                    pressure_kpa=selected_pressure_kpa,
                    temperature_k=selected_temperature_k,
                    universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
                    molar_mass=MOLAR_MASS_AIR_KG_MOL,
                    a=VAN_DER_WAALS_A_AIR,
                    b=VAN_DER_WAALS_B_AIR,
                    tolerance=NEWTON_RAPHSON_TOLERANCE,
                    max_iterations=NEWTON_RAPHSON_MAX_ITERATIONS,
                )
                vdw_ok = True
            except (ValueError, RuntimeError) as exc_vdw:
                vdw_ok = False
                st.error(f"Van der Waals no convergió: {exc_vdw}")

            try:
                density_bb_sample, bb_iterations = calculate_beattie_bridgeman_density_with_iterations(
                    pressure_kpa=selected_pressure_kpa,
                    temperature_k=selected_temperature_k,
                    universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
                    molar_mass=MOLAR_MASS_AIR_KG_MOL,
                    A0=BEATTIE_BRIDGEMAN_A0_AIR,
                    a=BEATTIE_BRIDGEMAN_A_AIR,
                    B0=BEATTIE_BRIDGEMAN_B0_AIR,
                    b=BEATTIE_BRIDGEMAN_B_AIR,
                    c=BEATTIE_BRIDGEMAN_C_AIR,
                    tolerance=NEWTON_RAPHSON_TOLERANCE,
                    max_iterations=NEWTON_RAPHSON_MAX_ITERATIONS,
                )
                bb_ok = True
            except (ValueError, RuntimeError) as exc_bb:
                bb_ok = False
                st.error(f"Beattie-Bridgeman no convergió: {exc_bb}")

            # Métricas de convergencia
            col_nr1, col_nr2 = st.columns(2)
            if vdw_ok:
                col_nr1.metric("Iteraciones Van der Waals", len(vdw_iterations))
            if bb_ok:
                col_nr2.metric("Iteraciones Beattie-Bridgeman", len(bb_iterations))

            # Tablas de iteraciones
            _iter_cols = {
                "iteration":        "Iteración",
                "rho_m_old":        "ρₘ anterior [mol/m³]",
                "f_value":          "f(ρₘ)",
                "derivative_value": "f'(ρₘ)",
                "rho_m_new":        "ρₘ nuevo [mol/m³]",
                "error":            "Error",
            }

            col_t1, col_t2 = st.columns(2)

            if vdw_ok:
                vdw_df = pd.DataFrame(vdw_iterations).rename(columns=_iter_cols)
                col_t1.markdown("**Van der Waals**")
                col_t1.dataframe(vdw_df, width="stretch", hide_index=True)

            if bb_ok:
                bb_df = pd.DataFrame(bb_iterations).rename(columns=_iter_cols)
                col_t2.markdown("**Beattie-Bridgeman**")
                col_t2.dataframe(bb_df, width="stretch", hide_index=True)

            st.divider()

            # ── Caso de comprobación (Tabla 8 del documento) ─────────────────
            st.subheader("Caso de comprobación")
            st.caption(
                "El documento del proyecto propone un caso de comprobación para "
                "verificar unidades y consistencia numérica."
            )

            # Parámetros de referencia
            _REF_INLET   = 220.0
            _REF_OUTLET  = 101.325
            _REF_TEMP    = 873.0
            _REF_THRUST  = 27_300.0
            _REF_SPEED   = 850.0
            _REF_SAMPLE  = 170.0
            _REF_TOL_P   = 1.0   # kPa
            _REF_TOL_T   = 1.0   # K
            _REF_TOL_V   = 1.0   # km/h o lbf (misma escala)

            _params_match = (
                abs(inlet_pressure_kpa   - _REF_INLET)  <= _REF_TOL_P
                and abs(outlet_pressure_kpa  - _REF_OUTLET) <= _REF_TOL_P
                and abs(temperature_k        - _REF_TEMP)   <= _REF_TOL_T
                and abs(thrust_lbf           - _REF_THRUST) <= _REF_TOL_V
                and abs(cruise_speed_kmh     - _REF_SPEED)  <= _REF_TOL_V
                and abs(sample_pressure_kpa  - _REF_SAMPLE) <= _REF_TOL_P
            )

            if not _params_match:
                st.info(
                    "Para ejecutar esta validación, use los parámetros de referencia "
                    "indicados arriba:\n\n"
                    "- Presión de entrada: **220 kPa** · Presión de salida: **101.325 kPa**\n"
                    "- Temperatura de entrada: **873 K**\n"
                    "- Empuje: **27 300 lbf** · Velocidad de crucero: **850 km/h**\n"
                    "- Presión de muestra: **170 kPa**",
                    icon="ℹ",
                )
            else:
                # Valores esperados según Tabla 8
                _check_rows = [
                    ("Gasto másico [kg/s]",              514.32,  mass_flow_rate,                    0.5,   "kg/s"),
                    ("Temperatura estática [K]",          811.00,  float(row["static_temperature_k"]), 1.0,   "K"),
                    ("Velocidad del aire [m/s]",          353.01,  float(row["velocity_m_s"]),         1.0,   "m/s"),
                    ("Número de Mach",                      0.6184, float(row["mach_number"]),          0.005, ""),
                    ("Densidad ideal [kg/m³]",             0.73041, float(row["density_ideal_kg_m3"]), 0.001, "kg/m³"),
                    ("Densidad Van der Waals [kg/m³]",     0.73011, float(row["density_vdw_kg_m3"]),   0.001, "kg/m³"),
                    ("Densidad Beattie-Bridgeman [kg/m³]", 0.72992, float(row["density_bb_kg_m3"]),   0.001, "kg/m³"),
                ]

                check_records = []
                for variable, esperado, calculado, tolerancia, _ in _check_rows:
                    diff = abs(calculado - esperado)
                    estado = "OK" if diff <= tolerancia else "Revisar"
                    check_records.append({
                        "Variable":            variable,
                        "Valor esperado":      esperado,
                        "Valor calculado":     round(calculado, 5),
                        "Diferencia absoluta": round(diff, 5),
                        "Estado":              estado,
                    })

                check_df = pd.DataFrame(check_records)
                st.dataframe(check_df, width="stretch", hide_index=True)

                n_ok = sum(1 for r in check_records if r["Estado"] == "OK")
                n_total = len(check_records)
                if n_ok == n_total:
                    st.success(f"Todas las variables pasan la comprobación ({n_ok}/{n_total}).")
                else:
                    st.warning(
                        f"{n_ok}/{n_total} variables dentro de la tolerancia. "
                        "Revise las filas marcadas como 'Revisar'."
                    )

        # ── Pestaña 6: Exportación CSV ────────────────────────────────────────
        with tab_csv:
            st.subheader("Exportar resultados")
            st.info(
                "El CSV incluye columnas comparativas para los tres modelos de densidad "
                "(gas ideal, Van der Waals y Beattie-Bridgeman), sus áreas, radios y "
                "desviaciones porcentuales respecto al gas ideal.",
                icon="ℹ",
            )
            st.dataframe(df.head(5), width="stretch")
            st.download_button(
                label="Descargar CSV completo",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="turbofan_nozzle_results.csv",
                mime="text/csv",
                width="stretch",
            )

    except ValueError as exc:
        # Errores de validación de parámetros (p. ej. P_salida > P₀)
        st.error(f"Error en los parámetros de entrada: {exc}")
    except Exception as exc:
        # Cualquier error inesperado en el cálculo
        st.error(f"Error inesperado: {exc}")

else:
    st.info("Configura los parámetros en el panel lateral y presiona **Calcular**.")

# ── Pie de página ─────────────────────────────────────────────────────────────

st.markdown("""
<div class="ipn-footer">
    <strong>Proyecto académico</strong> desarrollado en
    ESIME Azcapotzalco – Instituto Politécnico Nacional.
    Uso educativo y de investigación.<br>
    Desarrollado con Python, Streamlit, NumPy, Pandas y Plotly.
</div>
""", unsafe_allow_html=True)
