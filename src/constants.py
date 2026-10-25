"""Constantes termodinámicas del aire seco para el modelo académico simplificado.

Este módulo centraliza las constantes del gas de trabajo (aire seco) utilizadas
en los cálculos isentrópicos del proyecto. Se asume un gas caloricamente perfecto
con propiedades constantes a lo largo del análisis.

Notas
-----
- Estas constantes corresponden al aire seco estándar a temperatura ambiente.
- Pertenecen al modelo académico simplificado de la versión actual.
- En futuras versiones podrían reemplazarse por propiedades variables con temperatura,
  incorporando correlaciones de Cp(T) y γ(T) para mayor precisión a altas temperaturas.
"""

# Razón de calores específicos del aire seco a temperatura ambiente [adimensional]
GAMMA_AIR = 1.4

# Calor específico a presión constante del aire seco [J/(kg·K)]
CP_AIR_J_KG_K = 1005.0

# Constante específica del aire [J/(kg·K)]
# Calculada como R = Rᵤ / M_molar = 8.314 / 0.02897 ≈ 287 J/(kg·K)
R_AIR_J_KG_K = 287.0

# Constante universal de los gases [J/(mol·K)]
UNIVERSAL_GAS_CONSTANT_J_MOL_K = 8.314

# Masa molar del aire seco [kg/mol]
MOLAR_MASS_AIR_KG_MOL = 0.02897

# ── Factores de conversión de unidades ────────────────────────────────────────

# Factor de conversión de libras-fuerza a newtons [N/lbf]
# 1 lbf es la fuerza que ejerce una libra masa bajo gravedad estándar (9.80665 m/s²)
LBF_TO_NEWTON = 4.4482216152605

# Factor de conversión de kilómetros por hora a metros por segundo [m·s⁻¹ / km·h⁻¹]
KMH_TO_MPS = 1.0 / 3.6

# ── Valores de referencia para la estimación de gasto másico ──────────────────
# Corresponden a condiciones típicas de crucero de un turborreactor comercial
# (CFM56-7B27 como referencia académica). No deben usarse para diseño real.

# Empuje de referencia en crucero [lbf]
DEFAULT_THRUST_LBF = 27300.0

# Velocidad de crucero de referencia [km/h]
DEFAULT_CRUISE_SPEED_KMH = 850.0

# ── Constantes de Van der Waals para aire ─────────────────────────────────────
# La ecuación de Van der Waals corrige el gas ideal con dos parámetros:
#   a : atracción intermolecular [Pa·m⁶/mol²]  → aumenta la presión efectiva
#   b : volumen excluido por mol  [m³/mol]      → reduce el volumen disponible
#
# Unidades del sistema: Pa, m³, mol, K, J — deben usarse de forma consistente.
# La ecuación de estado es:
#   (P + a·ρₘ²)(1/ρₘ - b) = Rᵤ·T
# donde ρₘ es la densidad molar [mol/m³].

# Constante de atracción intermolecular para aire [Pa·m⁶/mol²]
VAN_DER_WAALS_A_AIR = 0.13580

# Volumen excluido por mol de aire [m³/mol]
VAN_DER_WAALS_B_AIR = 0.000036525

# ── Parámetros del método de Newton-Raphson ───────────────────────────────────
# Controlan la convergencia del solucionador numérico empleado para resolver
# ecuaciones de estado implícitas (Van der Waals, Beattie-Bridgeman, etc.).

# Tolerancia de convergencia: detiene la iteración cuando |ρ_nuevo - ρ_viejo| < tolerancia
NEWTON_RAPHSON_TOLERANCE = 1e-12

# Número máximo de iteraciones permitidas antes de lanzar error de divergencia
NEWTON_RAPHSON_MAX_ITERATIONS = 100

# ── Constantes de Beattie-Bridgeman para aire ─────────────────────────────────
# La ecuación de Beattie-Bridgeman es un modelo de cinco parámetros que corrige
# el gas ideal para condiciones de presión y temperatura moderadas. Su forma
# en términos del volumen molar v = 1/ρₘ es:
#
#   P = (Rᵤ·T/v²)(1 - c/(v·T³))(v + B) - A/v²
#   A = A₀(1 - a/v),   B = B₀(1 - b/v)
#
# Unidades del sistema: Pa, m³/mol, K, J/(mol·K)
# Estas constantes ya están convertidas para trabajar con esas unidades.
# Se usan para comparar la densidad resultante contra gas ideal y Van der Waals.
#
# Fuente: tabla de constantes Beattie-Bridgeman para aire del documento del proyecto.

# Parámetro de atracción intermolecular [Pa·m⁶/mol²]
BEATTIE_BRIDGEMAN_A0_AIR = 0.1318441

# Corrección de primer orden al parámetro A [m³/mol]
BEATTIE_BRIDGEMAN_A_AIR = 0.00001931

# Parámetro de volumen efectivo [m³/mol]
BEATTIE_BRIDGEMAN_B0_AIR = 0.00004611

# Corrección de primer orden al parámetro B [m³/mol] — puede ser negativo
BEATTIE_BRIDGEMAN_B_AIR = -0.000001101

# Parámetro de temperatura (modela imperfecciones a baja T) [m³·K³/mol]
BEATTIE_BRIDGEMAN_C_AIR = 43.4
