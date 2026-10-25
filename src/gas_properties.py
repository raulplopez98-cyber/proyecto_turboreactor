"""Propiedades termodinámicas del gas para el análisis de toberas de turbofán.

Supuestos físicos generales del módulo
---------------------------------------
- Gas caloricamente perfecto: γ y Cp se tratan como constantes a una temperatura dada.
- Gas ideal: la ecuación de estado es P = ρ R T (sin correcciones de compresibilidad real).
- Se trabaja con la constante específica del gas R = Rᵤ / M_molar [J/(kg·K)].
  Para aire seco: R ≈ 287.05 J/(kg·K).
"""

import math
from dataclasses import dataclass


@dataclass
class GasProperties:
    """Contenedor de propiedades termodinámicas de un gas.

    Agrupa los parámetros que caracterizan completamente a un gas caloricamente
    perfecto para cálculos de flujo compresible.

    Atributos
    ---------
    gamma : float
        Razón de calores específicos γ = Cp / Cv (adimensional).
        Aire a temperatura ambiente: ~1.4.
        Gases de combustión calientes: ~1.30–1.35.
    R : float
        Constante específica del gas [J/(kg·K)].
        Relacionada con la constante universal: R = Rᵤ / M_molar.
    Cp : float
        Calor específico a presión constante [J/(kg·K)].
    Cv : float
        Calor específico a volumen constante [J/(kg·K)].
        Relación termodinámica: Cv = Cp - R.
    name : str
        Identificador del gas (informativo).
    """
    gamma: float       # razón de calores específicos Cp/Cv
    R: float           # constante específica del gas [J/(kg·K)]
    Cp: float          # calor específico a presión constante [J/(kg·K)]
    Cv: float          # calor específico a volumen constante [J/(kg·K)]
    name: str = "air"


def get_air_properties(T: float = 300.0) -> GasProperties:
    """Devuelve las propiedades estándar del aire seco a una temperatura dada.

    Supuestos
    ---------
    - Aire seco tratado como gas caloricamente perfecto.
    - Las propiedades se evalúan a temperatura estática T.

    Parámetros
    ----------
    T : float
        Temperatura estática [K]. Valor de referencia: 300 K.

    Retorna
    -------
    GasProperties
        Propiedades del aire seco a la temperatura indicada.
    """
    pass


def get_combustion_gas_properties(FAR: float, T: float = 1200.0) -> GasProperties:
    """Devuelve propiedades aproximadas de gases de combustión dado el FAR.

    Supuestos
    ---------
    - Mezcla homogénea de productos de combustión de queroseno.
    - γ y Cp se estiman en función de FAR y temperatura mediante correlaciones
      empíricas simplificadas (aproximación para análisis preliminar).

    Parámetros
    ----------
    FAR : float
        Relación combustible-aire en masa (adimensional).
        Rango típico en turbofán: 0.02–0.04.
    T : float
        Temperatura estática [K]. Referencia: 1200 K.

    Retorna
    -------
    GasProperties
        Propiedades aproximadas de la mezcla de gases calientes.
    """
    pass


def calculate_density(
    pressure_kpa: float,
    temperature_k: float,
    gas_constant: float,
) -> float:
    """Calcula la densidad del gas a partir de la ecuación de estado del gas ideal.

    Supuestos
    ---------
    - Gas ideal: P = ρ R T  →  ρ = P / (R T).
    - No se aplican factores de compresibilidad (Z = 1).

    Fórmula
    -------
    ρ = (pressure_kpa × 1000) / (R × T)

    Donde el factor 1000 convierte kPa a Pa para obtener ρ en kg/m³.

    Parámetros
    ----------
    pressure_kpa : float
        Presión estática [kPa]. Debe ser > 0.
    temperature_k : float
        Temperatura estática [K]. Debe ser > 0.
    gas_constant : float
        Constante específica del gas R [J/(kg·K)]. Debe ser > 0.

    Retorna
    -------
    float
        Densidad ρ [kg/m³].

    Excepciones
    -----------
    ValueError
        Si cualquier argumento no es estrictamente positivo.
    """
    if pressure_kpa <= 0:
        raise ValueError(f"pressure_kpa must be > 0, got {pressure_kpa}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    if gas_constant <= 0:
        raise ValueError(f"gas_constant must be > 0, got {gas_constant}.")

    # Conversión de unidades: 1 kPa = 1000 Pa
    pressure_pa = pressure_kpa * 1000.0
    # Ley del gas ideal: ρ = P / (R T)
    return pressure_pa / (gas_constant * temperature_k)


def calculate_speed_of_sound(
    gamma: float,
    gas_constant: float,
    temperature_k: float,
) -> float:
    """Calcula la velocidad del sonido en un gas caloricamente perfecto.

    Supuestos
    ---------
    - Gas caloricamente perfecto con γ constante.
    - Propagación isentrópica de ondas de presión.

    Fórmula
    -------
    a = √(γ R T)

    Esta expresión se obtiene de la derivada isentrópica de la presión respecto
    a la densidad: a² = (∂P/∂ρ)_s = γ R T.

    Parámetros
    ----------
    gamma : float
        Razón de calores específicos γ (adimensional). Debe ser > 1.
    gas_constant : float
        Constante específica del gas R [J/(kg·K)]. Debe ser > 0.
    temperature_k : float
        Temperatura estática T [K]. Debe ser > 0.

    Retorna
    -------
    float
        Velocidad del sonido a [m/s].

    Excepciones
    -----------
    ValueError
        Si algún argumento viola su restricción.
    """
    if gamma <= 1:
        raise ValueError(f"gamma must be > 1, got {gamma}.")
    if gas_constant <= 0:
        raise ValueError(f"gas_constant must be > 0, got {gas_constant}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")

    # a = √(γ R T)
    return math.sqrt(gamma * gas_constant * temperature_k)


def calculate_cp_air(temperature_k: float) -> float:
    """Estima el Cp del aire mediante una aproximación lineal alrededor de 300 K.

    Supuestos
    ---------
    - Aire seco tratado como gas imperfecto con dependencia lineal de Cp con T.
    - La pendiente de 0.1 J/(kg·K²) es una simplificación válida en el rango
      200–1500 K para análisis de ciclos preliminares.
    - No es válida para temperaturas de disociación (> 2500 K).

    Fórmula
    -------
    Cp(T) = 1005 + 0.1 × (T - 300)   [J/(kg·K)]

    Referencia: Cp del aire estándar a 300 K ≈ 1005 J/(kg·K).

    Parámetros
    ----------
    temperature_k : float
        Temperatura estática T [K]. Debe ser > 0.

    Retorna
    -------
    float
        Calor específico a presión constante Cp [J/(kg·K)].

    Excepciones
    -----------
    ValueError
        Si temperature_k <= 0.
    """
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    # Cp lineal: valor de referencia 1005 J/(kg·K) a 300 K, con pendiente 0.1 J/(kg·K²)
    return 1005.0 + 0.1 * (temperature_k - 300.0)


def calculate_gamma(cp: float, gas_constant: float) -> float:
    """Calcula la razón de calores específicos γ a partir de Cp y R.

    Supuestos
    ---------
    - Gas caloricamente perfecto: Cv = Cp - R  (relación de Mayer).
    - Cp y R se evalúan a la misma temperatura.

    Fórmulas
    --------
    Cv = Cp - R          (relación de Mayer para gas ideal)
    γ  = Cp / Cv = Cp / (Cp - R)

    La condición Cp > R garantiza Cv > 0 y γ > 1, físicamente requerido
    para que la velocidad del sonido sea real.

    Parámetros
    ----------
    cp : float
        Calor específico a presión constante Cp [J/(kg·K)]. Debe ser > R.
    gas_constant : float
        Constante específica del gas R [J/(kg·K)]. Debe ser > 0.

    Retorna
    -------
    float
        Razón de calores específicos γ (adimensional).

    Excepciones
    -----------
    ValueError
        Si gas_constant <= 0 o cp <= gas_constant.
    """
    if gas_constant <= 0:
        raise ValueError(f"gas_constant must be > 0, got {gas_constant}.")
    if cp <= gas_constant:
        raise ValueError(
            f"cp ({cp}) must be greater than gas_constant ({gas_constant})."
        )
    # γ = Cp / (Cp - R)  derivado de la relación de Mayer
    return cp / (cp - gas_constant)


def calculate_ideal_gas_density_molar(
    pressure_kpa: float,
    temperature_k: float,
    universal_gas_constant: float,
    molar_mass: float,
) -> float:
    """Calcula la densidad del gas ideal a partir de la formulación molar.

    Esta función es equivalente a `calculate_density` con la constante específica R,
    pero usa la constante universal de los gases Rᵤ y la masa molar explícitamente.
    Sirve como base para comparar ecuaciones de estado reales (Van der Waals,
    Beattie-Bridgeman) que expresan la presión en términos de densidad molar.

    Formulación
    -----------
    Partiendo de la ley del gas ideal en forma molar:
        P = (n/V) × Rᵤ × T    [n/V = densidad molar en mol/m³]
    →   ρ_molar = P / (Rᵤ × T)
    →   ρ_masa  = ρ_molar × M   [kg/m³]

    Equivalencia con la constante específica
    ----------------------------------------
    ρ = P / (R × T)  donde R = Rᵤ / M
    ρ = P × M / (Rᵤ × T)   ← misma expresión

    Unidades esperadas
    ------------------
    - pressure_kpa           : kPa  → se convierte internamente a Pa (× 1000)
    - temperature_k          : K
    - universal_gas_constant : J/(mol·K)   — valor estándar: 8.314
    - molar_mass             : kg/mol      — aire seco: 0.02897

    Parámetros
    ----------
    pressure_kpa : float
        Presión estática [kPa]. Debe ser > 0.
    temperature_k : float
        Temperatura estática [K]. Debe ser > 0.
    universal_gas_constant : float
        Constante universal de los gases Rᵤ [J/(mol·K)]. Debe ser > 0.
    molar_mass : float
        Masa molar del gas [kg/mol]. Debe ser > 0.

    Retorna
    -------
    float
        Densidad másica ρ [kg/m³].

    Excepciones
    -----------
    ValueError
        Si cualquier argumento no es estrictamente positivo.
    """
    if pressure_kpa <= 0:
        raise ValueError(f"pressure_kpa must be > 0, got {pressure_kpa}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    if universal_gas_constant <= 0:
        raise ValueError(f"universal_gas_constant must be > 0, got {universal_gas_constant}.")
    if molar_mass <= 0:
        raise ValueError(f"molar_mass must be > 0, got {molar_mass}.")

    pressure_pa = pressure_kpa * 1000.0
    molar_density_mol_m3 = pressure_pa / (universal_gas_constant * temperature_k)
    return molar_density_mol_m3 * molar_mass


def calculate_van_der_waals_density_with_iterations(
    pressure_kpa: float,
    temperature_k: float,
    universal_gas_constant: float,
    molar_mass: float,
    a: float,
    b: float,
    tolerance: float = 1e-12,
    max_iterations: int = 100,
) -> tuple:
    """Calcula la densidad con la ecuación de Van der Waals y devuelve la traza de iteraciones.

    La ecuación de Van der Waals corrige el gas ideal con dos términos:
    - `a·ρₘ²` modela la atracción entre moléculas (aumenta la presión efectiva).
    - `b` modela el volumen excluido por mol (reduce el volumen disponible).

    Ecuación de estado
    ------------------
    (P + a·ρₘ²)(1/ρₘ - b) = Rᵤ·T

    Se reformula como f(ρₘ) = 0 y se resuelve con Newton-Raphson porque no existe
    solución analítica explícita para ρₘ a P y T dados. El punto de arranque es
    la densidad molar del gas ideal: ρₘ₀ = P/(Rᵤ·T).

    Residuo y derivada
    ------------------
    f(ρₘ)  = (P + a·ρₘ²)(1/ρₘ - b) - Rᵤ·T
    f'(ρₘ) = 2a·ρₘ(1/ρₘ - b) - (P + a·ρₘ²)/ρₘ²

    Unidades esperadas
    ------------------
    - pressure_kpa           : kPa  → se convierte a Pa internamente
    - temperature_k          : K
    - universal_gas_constant : J/(mol·K)
    - molar_mass             : kg/mol
    - a                      : Pa·m⁶/mol²
    - b                      : m³/mol

    Parámetros
    ----------
    pressure_kpa : float
        Presión estática [kPa]. Debe ser > 0.
    temperature_k : float
        Temperatura estática [K]. Debe ser > 0.
    universal_gas_constant : float
        Constante universal de los gases Rᵤ [J/(mol·K)]. Debe ser > 0.
    molar_mass : float
        Masa molar del gas [kg/mol]. Debe ser > 0.
    a : float
        Constante de atracción intermolecular [Pa·m⁶/mol²]. Debe ser > 0.
    b : float
        Volumen excluido por mol [m³/mol]. Debe ser > 0.
    tolerance : float
        Criterio de parada: |ρ_nuevo - ρ_viejo| < tolerance. Por defecto 1e-12.
    max_iterations : int
        Número máximo de iteraciones permitidas. Por defecto 100.

    Retorna
    -------
    tuple
        (density_kg_m3, iterations_table) donde:
        - density_kg_m3   : float — densidad másica [kg/m³].
        - iterations_table: list[dict] — traza de cada iteración con claves:
          iteration, rho_m_old, f_value, derivative_value, rho_m_new, error.

    Excepciones
    -----------
    ValueError
        Si algún argumento viola su restricción o el método no converge.
    """
    if pressure_kpa <= 0:
        raise ValueError(f"pressure_kpa must be > 0, got {pressure_kpa}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    if universal_gas_constant <= 0:
        raise ValueError(f"universal_gas_constant must be > 0, got {universal_gas_constant}.")
    if molar_mass <= 0:
        raise ValueError(f"molar_mass must be > 0, got {molar_mass}.")
    if a <= 0:
        raise ValueError(f"a must be > 0, got {a}.")
    if b <= 0:
        raise ValueError(f"b must be > 0, got {b}.")
    if tolerance <= 0:
        raise ValueError(f"tolerance must be > 0, got {tolerance}.")
    if max_iterations <= 0:
        raise ValueError(f"max_iterations must be > 0, got {max_iterations}.")

    pressure_pa = pressure_kpa * 1000.0
    ru_t = universal_gas_constant * temperature_k

    # Punto de arranque: densidad molar del gas ideal
    rho_m = pressure_pa / ru_t

    iterations_table = []

    for i in range(max_iterations):
        rho_m2 = rho_m * rho_m
        inv_rho = 1.0 / rho_m
        p_corrected = pressure_pa + a * rho_m2
        vol_corrected = inv_rho - b

        f_val = p_corrected * vol_corrected - ru_t
        df_val = 2.0 * a * rho_m * vol_corrected - p_corrected / rho_m2

        rho_new = rho_m - f_val / df_val
        error = abs(rho_new - rho_m)

        iterations_table.append({
            "iteration": i + 1,
            "rho_m_old": rho_m,
            "f_value": f_val,
            "derivative_value": df_val,
            "rho_m_new": rho_new,
            "error": error,
        })

        rho_m = rho_new

        if error < tolerance:
            return rho_m * molar_mass, iterations_table

    raise ValueError(
        f"Newton-Raphson no convergió en {max_iterations} iteraciones "
        f"(último error: {error:.3e}, tolerancia: {tolerance:.3e})."
    )


def calculate_van_der_waals_density(
    pressure_kpa: float,
    temperature_k: float,
    universal_gas_constant: float,
    molar_mass: float,
    a: float,
    b: float,
    tolerance: float = 1e-12,
    max_iterations: int = 100,
) -> float:
    """Calcula la densidad másica del gas con la ecuación de Van der Waals.

    Envuelve `calculate_van_der_waals_density_with_iterations` devolviendo
    únicamente la densidad másica final [kg/m³].

    Consulta el docstring de `calculate_van_der_waals_density_with_iterations`
    para detalles completos sobre la formulación, unidades y validaciones.

    Parámetros
    ----------
    pressure_kpa : float
        Presión estática [kPa]. Debe ser > 0.
    temperature_k : float
        Temperatura estática [K]. Debe ser > 0.
    universal_gas_constant : float
        Constante universal de los gases Rᵤ [J/(mol·K)]. Debe ser > 0.
    molar_mass : float
        Masa molar del gas [kg/mol]. Debe ser > 0.
    a : float
        Constante de atracción intermolecular de Van der Waals [Pa·m⁶/mol²]. Debe ser > 0.
    b : float
        Volumen excluido por mol de Van der Waals [m³/mol]. Debe ser > 0.
    tolerance : float
        Criterio de parada de Newton-Raphson. Por defecto 1e-12.
    max_iterations : int
        Iteraciones máximas de Newton-Raphson. Por defecto 100.

    Retorna
    -------
    float
        Densidad másica ρ [kg/m³].
    """
    density, _ = calculate_van_der_waals_density_with_iterations(
        pressure_kpa, temperature_k, universal_gas_constant,
        molar_mass, a, b, tolerance, max_iterations,
    )
    return density


def calculate_beattie_bridgeman_pressure_from_molar_density(
    molar_density: float,
    temperature_k: float,
    universal_gas_constant: float,
    A0: float,
    a: float,
    B0: float,
    b: float,
    c: float,
) -> float:
    """Calcula la presión con la ecuación de Beattie-Bridgeman dada la densidad molar.

    La ecuación de Beattie-Bridgeman es un modelo de cinco parámetros que
    corrige el gas ideal para condiciones de presión y temperatura moderadas.
    Utiliza el volumen molar v = 1/ρₘ como variable interna.

    Ecuación de estado
    ------------------
    P = (Rᵤ·T/v²)(1 - c/(v·T³))(v + B) - A/v²

    donde:
        A = A₀(1 - a/v)
        B = B₀(1 - b/v)
        v = 1/ρₘ   [m³/mol]

    Unidades esperadas
    ------------------
    - molar_density          : mol/m³
    - temperature_k          : K
    - universal_gas_constant : J/(mol·K)
    - A0                     : Pa·m⁶/mol²
    - a                      : m³/mol  (>= 0)
    - B0                     : m³/mol  (> 0)
    - b                      : m³/mol  (puede ser negativo)
    - c                      : m³·K³/mol  (>= 0)

    Parámetros
    ----------
    molar_density : float
        Densidad molar ρₘ [mol/m³]. Debe ser > 0.
    temperature_k : float
        Temperatura estática T [K]. Debe ser > 0.
    universal_gas_constant : float
        Constante universal de los gases Rᵤ [J/(mol·K)]. Debe ser > 0.
    A0 : float
        Parámetro de atracción [Pa·m⁶/mol²]. Debe ser > 0.
    a : float
        Corrección de primer orden a A [m³/mol]. Debe ser >= 0.
    B0 : float
        Parámetro de volumen efectivo [m³/mol]. Debe ser > 0.
    b : float
        Corrección de primer orden a B [m³/mol]. Puede ser negativo.
    c : float
        Parámetro de temperatura [m³·K³/mol]. Debe ser >= 0.

    Retorna
    -------
    float
        Presión P [Pa].

    Excepciones
    -----------
    ValueError
        Si algún argumento viola su restricción.
    """
    if molar_density <= 0:
        raise ValueError(f"molar_density must be > 0, got {molar_density}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    if universal_gas_constant <= 0:
        raise ValueError(f"universal_gas_constant must be > 0, got {universal_gas_constant}.")
    if A0 <= 0:
        raise ValueError(f"A0 must be > 0, got {A0}.")
    if a < 0:
        raise ValueError(f"a must be >= 0, got {a}.")
    if B0 <= 0:
        raise ValueError(f"B0 must be > 0, got {B0}.")
    if c < 0:
        raise ValueError(f"c must be >= 0, got {c}.")

    v = 1.0 / molar_density
    A = A0 * (1.0 - a / v)
    B = B0 * (1.0 - b / v)
    v2 = v * v
    epsilon = c / (v * temperature_k ** 3)
    return (universal_gas_constant * temperature_k / v2) * (1.0 - epsilon) * (v + B) - A / v2


def calculate_beattie_bridgeman_density_with_iterations(
    pressure_kpa: float,
    temperature_k: float,
    universal_gas_constant: float,
    molar_mass: float,
    A0: float,
    a: float,
    B0: float,
    b: float,
    c: float,
    tolerance: float = 1e-12,
    max_iterations: int = 100,
) -> tuple:
    """Calcula la densidad con Beattie-Bridgeman vía Newton-Raphson y devuelve la traza.

    Resuelve f(ρₘ) = P_BB(ρₘ) - P_objetivo = 0 usando Newton-Raphson con
    derivada numérica central, partiendo del gas ideal como punto de arranque.

    Se usa derivada numérica en lugar de analítica para reducir el riesgo
    algebraico de la ecuación de cinco parámetros, cuya derivada exacta es
    compleja y propensa a errores de transcripción.

    Punto de arranque
    -----------------
    ρₘ₀ = P/(Rᵤ·T)   (gas ideal)

    Derivada numérica central
    -------------------------
    h = max(|ρₘ| × 10⁻⁶, 10⁻⁸)
    f'(ρₘ) = [f(ρₘ+h) - f(ρₘ-h)] / (2h)

    Si ρₘ - h ≤ 0, se usa diferencia hacia adelante: f' = [f(ρₘ+h) - f(ρₘ)] / h.

    Unidades esperadas
    ------------------
    - pressure_kpa           : kPa  → se convierte a Pa internamente
    - temperature_k          : K
    - universal_gas_constant : J/(mol·K)
    - molar_mass             : kg/mol
    - A0, a, B0, b, c       : ídem que `calculate_beattie_bridgeman_pressure_from_molar_density`

    Parámetros
    ----------
    pressure_kpa : float
        Presión estática [kPa]. Debe ser > 0.
    temperature_k : float
        Temperatura estática [K]. Debe ser > 0.
    universal_gas_constant : float
        Constante universal de los gases Rᵤ [J/(mol·K)]. Debe ser > 0.
    molar_mass : float
        Masa molar del gas [kg/mol]. Debe ser > 0.
    A0 : float
        Parámetro de atracción [Pa·m⁶/mol²]. Debe ser > 0.
    a : float
        Corrección de primer orden a A [m³/mol]. Debe ser >= 0.
    B0 : float
        Parámetro de volumen efectivo [m³/mol]. Debe ser > 0.
    b : float
        Corrección de primer orden a B [m³/mol]. Puede ser negativo.
    c : float
        Parámetro de temperatura [m³·K³/mol]. Debe ser >= 0.
    tolerance : float
        Criterio de parada |ρ_nuevo - ρ_viejo| < tolerance. Por defecto 1e-12.
    max_iterations : int
        Número máximo de iteraciones. Por defecto 100.

    Retorna
    -------
    tuple
        (density_kg_m3, iterations_table) donde:
        - density_kg_m3    : float — densidad másica [kg/m³].
        - iterations_table : list[dict] — traza de cada iteración con claves:
          iteration, rho_m_old, f_value, derivative_value, rho_m_new, error.

    Excepciones
    -----------
    ValueError
        Si algún argumento viola su restricción, la derivada no es finita,
        o el método no converge.
    """
    if pressure_kpa <= 0:
        raise ValueError(f"pressure_kpa must be > 0, got {pressure_kpa}.")
    if temperature_k <= 0:
        raise ValueError(f"temperature_k must be > 0, got {temperature_k}.")
    if universal_gas_constant <= 0:
        raise ValueError(f"universal_gas_constant must be > 0, got {universal_gas_constant}.")
    if molar_mass <= 0:
        raise ValueError(f"molar_mass must be > 0, got {molar_mass}.")
    if A0 <= 0:
        raise ValueError(f"A0 must be > 0, got {A0}.")
    if a < 0:
        raise ValueError(f"a must be >= 0, got {a}.")
    if B0 <= 0:
        raise ValueError(f"B0 must be > 0, got {B0}.")
    if c < 0:
        raise ValueError(f"c must be >= 0, got {c}.")
    if tolerance <= 0:
        raise ValueError(f"tolerance must be > 0, got {tolerance}.")
    if max_iterations <= 0:
        raise ValueError(f"max_iterations must be > 0, got {max_iterations}.")

    pressure_pa = pressure_kpa * 1000.0
    rho_m = pressure_pa / (universal_gas_constant * temperature_k)

    def _f(rho: float) -> float:
        return calculate_beattie_bridgeman_pressure_from_molar_density(
            rho, temperature_k, universal_gas_constant, A0, a, B0, b, c
        ) - pressure_pa

    iterations_table = []
    error = float("inf")

    for i in range(max_iterations):
        f_val = _f(rho_m)
        h = max(abs(rho_m) * 1e-6, 1e-8)

        if rho_m - h <= 0.0:
            # diferencia hacia adelante si el paso central llevaría a densidad negativa
            df_val = (_f(rho_m + h) - f_val) / h
        else:
            df_val = (_f(rho_m + h) - _f(rho_m - h)) / (2.0 * h)

        if not math.isfinite(df_val) or df_val == 0.0:
            raise ValueError(
                f"Derivada numérica no válida (df={df_val}) en iteración {i + 1}. "
                "Verifica las condiciones de entrada."
            )

        rho_new = rho_m - f_val / df_val
        error = abs(rho_new - rho_m)

        iterations_table.append({
            "iteration": i + 1,
            "rho_m_old": rho_m,
            "f_value": f_val,
            "derivative_value": df_val,
            "rho_m_new": rho_new,
            "error": error,
        })

        rho_m = rho_new

        if error < tolerance:
            return rho_m * molar_mass, iterations_table

    raise ValueError(
        f"Beattie-Bridgeman: Newton-Raphson no convergió en {max_iterations} iteraciones "
        f"(último error: {error:.3e}, tolerancia: {tolerance:.3e})."
    )


def calculate_beattie_bridgeman_density(
    pressure_kpa: float,
    temperature_k: float,
    universal_gas_constant: float,
    molar_mass: float,
    A0: float,
    a: float,
    B0: float,
    b: float,
    c: float,
    tolerance: float = 1e-12,
    max_iterations: int = 100,
) -> float:
    """Calcula la densidad másica del gas con la ecuación de Beattie-Bridgeman.

    Envuelve `calculate_beattie_bridgeman_density_with_iterations` devolviendo
    únicamente la densidad másica final [kg/m³].

    Consulta el docstring de `calculate_beattie_bridgeman_density_with_iterations`
    para detalles completos sobre la formulación, unidades y validaciones.

    Retorna
    -------
    float
        Densidad másica ρ [kg/m³].
    """
    density, _ = calculate_beattie_bridgeman_density_with_iterations(
        pressure_kpa, temperature_k, universal_gas_constant,
        molar_mass, A0, a, B0, b, c, tolerance, max_iterations,
    )
    return density


def speed_of_sound(gamma: float, R: float, T: float) -> float:
    """Calcula la velocidad del sonido en un gas caloricamente perfecto.

    Función de compatibilidad — se prefiere `calculate_speed_of_sound`
    para uso nuevo, ya que incluye validaciones de entrada.

    Supuestos
    ---------
    - Gas caloricamente perfecto con γ constante.

    Fórmula
    -------
    a = √(γ R T)

    Parámetros
    ----------
    gamma : float
        Razón de calores específicos γ (adimensional).
    R : float
        Constante específica del gas [J/(kg·K)].
    T : float
        Temperatura estática [K].

    Retorna
    -------
    float
        Velocidad del sonido a [m/s].
    """
    pass
