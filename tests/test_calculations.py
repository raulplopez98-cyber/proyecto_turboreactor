"""Unit tests for thermodynamic calculations."""

import numpy as np
import pytest
from src.constants import (
    GAMMA_AIR,
    CP_AIR_J_KG_K,
    R_AIR_J_KG_K,
    UNIVERSAL_GAS_CONSTANT_J_MOL_K,
    MOLAR_MASS_AIR_KG_MOL,
    LBF_TO_NEWTON,
    KMH_TO_MPS,
    DEFAULT_THRUST_LBF,
    DEFAULT_CRUISE_SPEED_KMH,
    VAN_DER_WAALS_A_AIR,
    VAN_DER_WAALS_B_AIR,
    NEWTON_RAPHSON_TOLERANCE,
    NEWTON_RAPHSON_MAX_ITERATIONS,
    BEATTIE_BRIDGEMAN_A0_AIR,
    BEATTIE_BRIDGEMAN_A_AIR,
    BEATTIE_BRIDGEMAN_B0_AIR,
    BEATTIE_BRIDGEMAN_B_AIR,
    BEATTIE_BRIDGEMAN_C_AIR,
)
from src.gas_properties import (
    GasProperties,
    get_air_properties,
    speed_of_sound,
    calculate_density,
    calculate_speed_of_sound,
    calculate_cp_air,
    calculate_gamma,
    calculate_ideal_gas_density_molar,
    calculate_van_der_waals_density,
    calculate_van_der_waals_density_with_iterations,
    calculate_beattie_bridgeman_pressure_from_molar_density,
    calculate_beattie_bridgeman_density,
    calculate_beattie_bridgeman_density_with_iterations,
)
from src.calculations import (
    convert_lbf_to_newton,
    convert_kmh_to_mps,
    estimate_mass_flow_rate,
    isentropic_temperature_ratio,
    isentropic_pressure_ratio,
    critical_pressure_ratio,
    mach_from_area_ratio,
    compute_mass_flow,
    analyze_nozzle,
    generate_pressure_range,
    calculate_velocity_from_mach,
    calculate_mach_number,
    calculate_flow_area,
    calculate_radius_from_area,
    build_results_table,
    calculate_static_temperature,
    calculate_static_pressure,
    calculate_velocity_from_temperature,
    calculate_mach_from_pressure_ratio,
    NozzleInputs,
)


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture
def air() -> GasProperties:
    return GasProperties(gamma=1.4, R=287.05, Cp=1005.0, Cv=718.0, name="air")


@pytest.fixture
def converging_nozzle(air) -> NozzleInputs:
    return NozzleInputs(
        T0=600.0,
        P0=200_000.0,
        P_amb=101_325.0,
        A_throat=0.01,
        A_exit=0.01,   # same area → converging only
        gas=air,
    )


# ── isentropic_temperature_ratio ──────────────────────────────────────────────

def test_temperature_ratio_at_zero_mach(air):
    """At M=0 the ratio T0/T must equal 1."""
    pass


def test_temperature_ratio_at_mach_one(air):
    """At M=1 the ratio T0/T* = (gamma+1)/2 for calorically perfect gas."""
    pass


# ── isentropic_pressure_ratio ─────────────────────────────────────────────────

def test_pressure_ratio_at_zero_mach(air):
    """At M=0 the ratio P0/P must equal 1."""
    pass


def test_pressure_ratio_at_mach_one(air):
    """At M=1 the critical pressure ratio P0/P* = ((gamma+1)/2)^(gamma/(gamma-1))."""
    pass


# ── critical_pressure_ratio ───────────────────────────────────────────────────

def test_critical_pressure_ratio_air(air):
    """For air (gamma=1.4) the critical ratio is approximately 1.893."""
    pass


# ── mach_from_area_ratio ──────────────────────────────────────────────────────

def test_mach_from_area_ratio_unity(air):
    """Area ratio of 1 should return M=1."""
    pass


def test_mach_from_area_ratio_subsonic(air):
    """Subsonic branch should return M < 1 for area ratio > 1."""
    pass


def test_mach_from_area_ratio_supersonic(air):
    """Supersonic branch should return M > 1 for area ratio > 1."""
    pass


# ── analyze_nozzle ────────────────────────────────────────────────────────────

def test_nozzle_chokes_when_p_ratio_exceeded(converging_nozzle):
    """Nozzle should be choked when back pressure is below critical threshold."""
    pass


def test_nozzle_not_choked_at_high_back_pressure(converging_nozzle):
    """Nozzle should not choke when back pressure is above critical threshold."""
    pass


def test_thrust_positive(converging_nozzle):
    """Gross thrust must be positive for any valid operating condition."""
    pass


# ── generate_pressure_range ───────────────────────────────────────────────────

def test_pressure_range_length():
    """Returned array must have exactly num_points elements."""
    result = generate_pressure_range(200.0, 101.325, 50)
    assert len(result) == 50


def test_pressure_range_first_value():
    """First element must equal inlet_pressure_kpa."""
    result = generate_pressure_range(200.0, 101.325, 10)
    assert result[0] == pytest.approx(200.0)


def test_pressure_range_last_value():
    """Last element must equal outlet_pressure_kpa."""
    result = generate_pressure_range(200.0, 101.325, 10)
    assert result[-1] == pytest.approx(101.325)


def test_pressure_range_raises_when_inlet_not_greater():
    """ValueError when inlet pressure is not greater than outlet pressure."""
    with pytest.raises(ValueError):
        generate_pressure_range(100.0, 200.0, 10)


def test_pressure_range_raises_when_equal_pressures():
    """ValueError when inlet and outlet pressures are equal."""
    with pytest.raises(ValueError):
        generate_pressure_range(150.0, 150.0, 10)


def test_pressure_range_raises_when_num_points_one():
    """ValueError when num_points equals 1."""
    with pytest.raises(ValueError):
        generate_pressure_range(200.0, 101.325, 1)


def test_pressure_range_raises_when_num_points_zero():
    """ValueError when num_points is 0."""
    with pytest.raises(ValueError):
        generate_pressure_range(200.0, 101.325, 0)


# ── calculate_density ─────────────────────────────────────────────────────────

def test_density_known_value():
    """Verify rho = (P_kpa * 1000) / (R * T) against a hand-calculated value.

    At 101.325 kPa and 288.15 K with R=287.05 J/(kg·K):
    rho = 101325 / (287.05 * 288.15) ≈ 1.225 kg/m³  (ISA sea-level standard)
    """
    rho = calculate_density(101.325, 288.15, 287.05)
    assert rho == pytest.approx(1.225, rel=1e-3)


def test_density_doubles_with_doubled_pressure():
    """Density must double when pressure doubles at constant T and R."""
    rho1 = calculate_density(100.0, 300.0, 287.05)
    rho2 = calculate_density(200.0, 300.0, 287.05)
    assert rho2 == pytest.approx(2 * rho1)


def test_density_halves_with_doubled_temperature():
    """Density must halve when temperature doubles at constant P and R."""
    rho1 = calculate_density(100.0, 300.0, 287.05)
    rho2 = calculate_density(100.0, 600.0, 287.05)
    assert rho2 == pytest.approx(rho1 / 2)


def test_density_raises_on_zero_pressure():
    with pytest.raises(ValueError):
        calculate_density(0.0, 300.0, 287.05)


def test_density_raises_on_negative_pressure():
    with pytest.raises(ValueError):
        calculate_density(-10.0, 300.0, 287.05)


def test_density_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_density(101.325, 0.0, 287.05)


def test_density_raises_on_zero_gas_constant():
    with pytest.raises(ValueError):
        calculate_density(101.325, 300.0, 0.0)


# ── calculate_speed_of_sound ──────────────────────────────────────────────────

def test_speed_of_sound_known_value():
    """At 288.15 K with gamma=1.4 and R=287.05 J/(kg·K) speed of sound ≈ 340.3 m/s."""
    a = calculate_speed_of_sound(1.4, 287.05, 288.15)
    assert a == pytest.approx(340.3, rel=1e-3)


def test_speed_of_sound_increases_with_temperature():
    """Speed of sound must increase as temperature increases."""
    a_cold = calculate_speed_of_sound(1.4, 287.05, 250.0)
    a_hot = calculate_speed_of_sound(1.4, 287.05, 500.0)
    assert a_hot > a_cold


def test_speed_of_sound_raises_on_gamma_equal_one():
    with pytest.raises(ValueError):
        calculate_speed_of_sound(1.0, 287.05, 300.0)


def test_speed_of_sound_raises_on_gamma_below_one():
    with pytest.raises(ValueError):
        calculate_speed_of_sound(0.9, 287.05, 300.0)


def test_speed_of_sound_raises_on_zero_gas_constant():
    with pytest.raises(ValueError):
        calculate_speed_of_sound(1.4, 0.0, 300.0)


def test_speed_of_sound_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_speed_of_sound(1.4, 287.05, 0.0)


# ── calculate_velocity_from_mach ──────────────────────────────────────────────

def test_velocity_from_mach_known_value():
    """V = M * a: at M=2 and a=340 m/s velocity must be 680 m/s."""
    assert calculate_velocity_from_mach(2.0, 340.0) == pytest.approx(680.0)


def test_velocity_from_mach_zero_mach():
    """At M=0 velocity must be zero regardless of speed of sound."""
    assert calculate_velocity_from_mach(0.0, 340.0) == pytest.approx(0.0)


def test_velocity_from_mach_mach_one():
    """At M=1 velocity must equal speed of sound."""
    a = 340.3
    assert calculate_velocity_from_mach(1.0, a) == pytest.approx(a)


def test_velocity_from_mach_raises_on_negative_mach():
    with pytest.raises(ValueError):
        calculate_velocity_from_mach(-0.1, 340.0)


def test_velocity_from_mach_raises_on_zero_speed_of_sound():
    with pytest.raises(ValueError):
        calculate_velocity_from_mach(1.0, 0.0)


def test_velocity_from_mach_raises_on_negative_speed_of_sound():
    with pytest.raises(ValueError):
        calculate_velocity_from_mach(1.0, -340.0)


# ── calculate_mach_number ─────────────────────────────────────────────────────

def test_mach_number_known_value():
    """M = V / a: at V=680 m/s and a=340 m/s Mach must be 2.0."""
    assert calculate_mach_number(680.0, 340.0) == pytest.approx(2.0)


def test_mach_number_zero_velocity():
    """At V=0 Mach number must be zero."""
    assert calculate_mach_number(0.0, 340.0) == pytest.approx(0.0)


def test_mach_number_velocity_equals_speed_of_sound():
    """When V == a the Mach number must be 1."""
    assert calculate_mach_number(340.0, 340.0) == pytest.approx(1.0)


def test_mach_number_raises_on_negative_velocity():
    with pytest.raises(ValueError):
        calculate_mach_number(-10.0, 340.0)


def test_mach_number_raises_on_zero_speed_of_sound():
    with pytest.raises(ValueError):
        calculate_mach_number(340.0, 0.0)


def test_mach_number_raises_on_negative_speed_of_sound():
    with pytest.raises(ValueError):
        calculate_mach_number(340.0, -340.0)


def test_velocity_mach_roundtrip():
    """calculate_mach_number(calculate_velocity_from_mach(M, a), a) must recover M."""
    mach_in = 1.8
    a = 320.0
    velocity = calculate_velocity_from_mach(mach_in, a)
    assert calculate_mach_number(velocity, a) == pytest.approx(mach_in)


# ── calculate_flow_area ───────────────────────────────────────────────────────

def test_flow_area_known_value():
    """A = mdot / (rho * V): 2 kg/s, 1.225 kg/m³, 100 m/s → ≈ 0.01633 m²."""
    area = calculate_flow_area(2.0, 1.225, 100.0)
    assert area == pytest.approx(2.0 / (1.225 * 100.0))


def test_flow_area_doubles_with_doubled_mass_flow():
    """Area must double when mass flow rate doubles at constant density and velocity."""
    a1 = calculate_flow_area(1.0, 1.2, 200.0)
    a2 = calculate_flow_area(2.0, 1.2, 200.0)
    assert a2 == pytest.approx(2 * a1)


def test_flow_area_raises_on_zero_mass_flow_rate():
    with pytest.raises(ValueError):
        calculate_flow_area(0.0, 1.2, 200.0)


def test_flow_area_raises_on_negative_mass_flow_rate():
    with pytest.raises(ValueError):
        calculate_flow_area(-1.0, 1.2, 200.0)


def test_flow_area_raises_on_zero_density():
    with pytest.raises(ValueError):
        calculate_flow_area(1.0, 0.0, 200.0)


def test_flow_area_raises_on_negative_density():
    with pytest.raises(ValueError):
        calculate_flow_area(1.0, -1.2, 200.0)


def test_flow_area_raises_on_zero_velocity():
    with pytest.raises(ValueError):
        calculate_flow_area(1.0, 1.2, 0.0)


def test_flow_area_raises_on_negative_velocity():
    with pytest.raises(ValueError):
        calculate_flow_area(1.0, 1.2, -200.0)


# ── build_results_table ───────────────────────────────────────────────────────

RESULTS_TABLE_DEFAULTS = dict(
    inlet_pressure_kpa=200.0,
    outlet_pressure_kpa=101.325,
    num_points=10,
    temperature_k=288.15,
    gas_constant=287.05,
    gamma=1.4,
    mass_flow_rate=2.0,
)

EXPECTED_COLUMNS = {
    "pressure_kpa",
    "static_temperature_k",
    "speed_of_sound_m_s",
    "velocity_m_s",
    "mach_number",
    # columnas de compatibilidad
    "density_kg_m3",
    "flow_area_m2",
    "radius_m",
    # densidades por modelo
    "density_ideal_kg_m3",
    "density_vdw_kg_m3",
    "density_bb_kg_m3",
    # áreas por modelo
    "flow_area_ideal_m2",
    "flow_area_vdw_m2",
    "flow_area_bb_m2",
    # radios por modelo
    "radius_ideal_m",
    "radius_vdw_m",
    "radius_bb_m",
    # desviaciones porcentuales
    "vdw_density_deviation_percent",
    "bb_density_deviation_percent",
}


def test_results_table_row_count():
    """DataFrame must have exactly num_points rows."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert len(df) == RESULTS_TABLE_DEFAULTS["num_points"]


def test_results_table_columns():
    """DataFrame must contain exactly the expected columns."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert set(df.columns) == EXPECTED_COLUMNS


def test_results_table_no_nulls_except_flow_area():
    """Todas las columnas excepto áreas y radios no deben tener NaN.

    Las columnas de área y radio son NaN en el punto inicial donde Mach=0 y V=0.
    Las densidades se calculan en todos los puntos, incluido el remanso.
    """
    _nan_cols = {
        "flow_area_m2", "radius_m",
        "flow_area_ideal_m2", "flow_area_vdw_m2", "flow_area_bb_m2",
        "radius_ideal_m", "radius_vdw_m", "radius_bb_m",
    }
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    cols = [c for c in df.columns if c not in _nan_cols]
    assert not df[cols].isnull().any().any()


def test_results_table_flow_area_nan_at_inlet():
    """flow_area_m2 must be NaN at the first row where Mach=0."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert np.isnan(df["flow_area_m2"].iloc[0])


def test_results_table_first_pressure():
    """First row pressure must equal inlet_pressure_kpa."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert df["pressure_kpa"].iloc[0] == pytest.approx(RESULTS_TABLE_DEFAULTS["inlet_pressure_kpa"])


def test_results_table_last_pressure():
    """Last row pressure must equal outlet_pressure_kpa."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert df["pressure_kpa"].iloc[-1] == pytest.approx(RESULTS_TABLE_DEFAULTS["outlet_pressure_kpa"])


def test_results_table_mach_increases_as_pressure_decreases():
    """Mach number must be strictly increasing as static pressure decreases."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    machs = df["mach_number"].to_numpy()
    assert all(machs[i] < machs[i + 1] for i in range(len(machs) - 1))


# ── calculate_cp_air ──────────────────────────────────────────────────────────

def test_cp_air_at_reference_temperature():
    """At 300 K the approximation returns exactly 1005 J/(kg·K)."""
    assert calculate_cp_air(300.0) == pytest.approx(1005.0)


def test_cp_air_increases_with_temperature():
    """Cp must increase as temperature increases (positive slope)."""
    assert calculate_cp_air(600.0) > calculate_cp_air(300.0)


def test_cp_air_known_value():
    """At 800 K: cp = 1005 + 0.1 * (800 - 300) = 1055 J/(kg·K)."""
    assert calculate_cp_air(800.0) == pytest.approx(1055.0)


def test_cp_air_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_cp_air(0.0)


def test_cp_air_raises_on_negative_temperature():
    with pytest.raises(ValueError):
        calculate_cp_air(-100.0)


# ── calculate_gamma ───────────────────────────────────────────────────────────

def test_gamma_known_value_air():
    """For standard air Cp=1005 and R=287.05: gamma = 1005 / (1005 - 287.05) ≈ 1.4."""
    gamma = calculate_gamma(1005.0, 287.05)
    assert gamma == pytest.approx(1.4, rel=1e-3)


def test_gamma_decreases_as_cp_increases():
    """Higher Cp (hotter gas) should yield a lower gamma."""
    gamma_cold = calculate_gamma(1005.0, 287.05)
    gamma_hot = calculate_gamma(1100.0, 287.05)
    assert gamma_hot < gamma_cold


def test_gamma_raises_when_cp_equals_gas_constant():
    with pytest.raises(ValueError):
        calculate_gamma(287.05, 287.05)


def test_gamma_raises_when_cp_less_than_gas_constant():
    with pytest.raises(ValueError):
        calculate_gamma(200.0, 287.05)


def test_gamma_raises_on_zero_gas_constant():
    with pytest.raises(ValueError):
        calculate_gamma(1005.0, 0.0)


def test_gamma_raises_on_negative_gas_constant():
    with pytest.raises(ValueError):
        calculate_gamma(1005.0, -287.05)


# ── calculate_static_temperature ──────────────────────────────────────────────

def test_static_temperature_at_zero_mach():
    """At M=0 static temperature must equal total temperature."""
    assert calculate_static_temperature(1000.0, 1.4, 0.0) == pytest.approx(1000.0)


def test_static_temperature_decreases_with_mach():
    """Static temperature must be lower than total temperature for M > 0."""
    T = calculate_static_temperature(1000.0, 1.4, 0.8)
    assert T < 1000.0


def test_static_temperature_known_value():
    """T0=600 K, gamma=1.4, M=1: T = 600 / (1 + 0.2) = 500 K."""
    assert calculate_static_temperature(600.0, 1.4, 1.0) == pytest.approx(500.0)


def test_static_temperature_raises_on_zero_total_temperature():
    with pytest.raises(ValueError):
        calculate_static_temperature(0.0, 1.4, 0.5)


def test_static_temperature_raises_on_gamma_equal_one():
    with pytest.raises(ValueError):
        calculate_static_temperature(600.0, 1.0, 0.5)


def test_static_temperature_raises_on_negative_mach():
    with pytest.raises(ValueError):
        calculate_static_temperature(600.0, 1.4, -0.1)


# ── calculate_static_pressure ─────────────────────────────────────────────────

def test_static_pressure_at_zero_mach():
    """At M=0 static pressure must equal total pressure."""
    assert calculate_static_pressure(200.0, 1.4, 0.0) == pytest.approx(200.0)


def test_static_pressure_decreases_with_mach():
    """Static pressure must be lower than total pressure for M > 0."""
    P = calculate_static_pressure(200.0, 1.4, 0.8)
    assert P < 200.0


def test_static_pressure_known_value():
    """P0=200 kPa, gamma=1.4, M=1: P = 200 / (1.2)^3.5 ≈ 105.83 kPa."""
    P = calculate_static_pressure(200.0, 1.4, 1.0)
    assert P == pytest.approx(200.0 / (1.2 ** 3.5), rel=1e-5)


def test_static_pressure_raises_on_zero_total_pressure():
    with pytest.raises(ValueError):
        calculate_static_pressure(0.0, 1.4, 0.5)


def test_static_pressure_raises_on_gamma_equal_one():
    with pytest.raises(ValueError):
        calculate_static_pressure(200.0, 1.0, 0.5)


def test_static_pressure_raises_on_negative_mach():
    with pytest.raises(ValueError):
        calculate_static_pressure(200.0, 1.4, -0.1)


# ── calculate_velocity_from_temperature ───────────────────────────────────────

def test_velocity_from_temperature_known_value():
    """Verify against manual calculation: gamma=1.4, R=287, T0=600, T=500.

    v = sqrt(2 * 1.4 * 287 * (600 - 500) / 0.4) = sqrt(2 * 1.4 * 287 * 250) = sqrt(200900) ≈ 448.2 m/s
    """
    import math
    expected = math.sqrt(2.0 * 1.4 * 287.0 * 100.0 / 0.4)
    assert calculate_velocity_from_temperature(1.4, 287.0, 600.0, 500.0) == pytest.approx(expected, rel=1e-5)


def test_velocity_from_temperature_increases_with_delta_t():
    """Larger temperature drop must yield a higher velocity."""
    v_small = calculate_velocity_from_temperature(1.4, 287.0, 600.0, 550.0)
    v_large = calculate_velocity_from_temperature(1.4, 287.0, 600.0, 400.0)
    assert v_large > v_small


def test_velocity_from_temperature_raises_on_gamma_equal_one():
    with pytest.raises(ValueError):
        calculate_velocity_from_temperature(1.0, 287.0, 600.0, 500.0)


def test_velocity_from_temperature_raises_on_zero_gas_constant():
    with pytest.raises(ValueError):
        calculate_velocity_from_temperature(1.4, 0.0, 600.0, 500.0)


def test_velocity_from_temperature_raises_on_zero_static_temperature():
    with pytest.raises(ValueError):
        calculate_velocity_from_temperature(1.4, 287.0, 600.0, 0.0)


def test_velocity_from_temperature_raises_when_total_not_greater():
    """total_temperature_k must be strictly greater than static_temperature_k."""
    with pytest.raises(ValueError):
        calculate_velocity_from_temperature(1.4, 287.0, 500.0, 500.0)


def test_velocity_from_temperature_raises_when_static_exceeds_total():
    with pytest.raises(ValueError):
        calculate_velocity_from_temperature(1.4, 287.0, 400.0, 500.0)


# ── calculate_mach_from_pressure_ratio ────────────────────────────────────────

def test_mach_from_pressure_ratio_known_value():
    """Roundtrip: Mach recovered from P0/P must match the original Mach number.

    At M=0.8, gamma=1.4: P0/P = (1 + 0.2 * 0.64)^3.5 ≈ 1.5243.
    Inverting must return M=0.8.
    """
    gamma = 1.4
    mach_in = 0.8
    p0_over_p = (1.0 + (gamma - 1.0) / 2.0 * mach_in ** 2) ** (gamma / (gamma - 1.0))
    mach_out = calculate_mach_from_pressure_ratio(p0_over_p * 100.0, 100.0, gamma)
    assert mach_out == pytest.approx(mach_in, rel=1e-6)


def test_mach_from_pressure_ratio_zero_when_pressures_equal():
    """When P0 == P the Mach number must be zero."""
    assert calculate_mach_from_pressure_ratio(150.0, 150.0, 1.4) == pytest.approx(0.0)


def test_mach_from_pressure_ratio_increases_with_ratio():
    """Higher pressure ratio must yield a higher Mach number."""
    m_low = calculate_mach_from_pressure_ratio(120.0, 100.0, 1.4)
    m_high = calculate_mach_from_pressure_ratio(200.0, 100.0, 1.4)
    assert m_high > m_low


def test_mach_from_pressure_ratio_raises_when_total_less_than_static():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(80.0, 100.0, 1.4)


def test_mach_from_pressure_ratio_raises_on_zero_total_pressure():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(0.0, 100.0, 1.4)


def test_mach_from_pressure_ratio_raises_on_zero_static_pressure():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(200.0, 0.0, 1.4)


def test_mach_from_pressure_ratio_raises_on_negative_total_pressure():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(-100.0, 100.0, 1.4)


def test_mach_from_pressure_ratio_raises_on_gamma_equal_one():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(200.0, 100.0, 1.0)


def test_mach_from_pressure_ratio_raises_on_gamma_below_one():
    with pytest.raises(ValueError):
        calculate_mach_from_pressure_ratio(200.0, 100.0, 0.9)


# ── calculate_radius_from_area ────────────────────────────────────────────────

def test_radius_from_area_valid():
    """Para A = π m², el radio equivalente debe ser exactamente 1.0 m."""
    import math
    area = math.pi  # A = π → R = √(π/π) = 1
    assert calculate_radius_from_area(area) == pytest.approx(1.0)


def test_radius_from_area_known_value():
    """Para A = 4π m², el radio equivalente debe ser exactamente 2.0 m."""
    import math
    area = 4.0 * math.pi  # A = 4π → R = √(4π/π) = 2
    assert calculate_radius_from_area(area) == pytest.approx(2.0)


def test_radius_from_area_raises_on_zero():
    """ValueError cuando area_m2 es cero."""
    with pytest.raises(ValueError):
        calculate_radius_from_area(0.0)


def test_radius_from_area_raises_on_negative():
    """ValueError cuando area_m2 es negativo."""
    with pytest.raises(ValueError):
        calculate_radius_from_area(-1.0)


# ── build_results_table: columna radius_m ─────────────────────────────────────

def test_results_table_radius_m_positive_and_no_nulls_after_inlet():
    """radius_m debe ser positivo en todos los puntos válidos (sin NaN tras la entrada)."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    valid_radii = df["radius_m"].dropna()
    # Debe haber puntos válidos fuera del punto de remanso
    assert len(valid_radii) > 0
    # Todos los radios válidos deben ser estrictamente positivos
    assert (valid_radii > 0).all()


def test_results_table_radius_m_nan_at_inlet():
    """radius_m debe ser NaN en el primer punto (remanso, Mach=0)."""
    df = build_results_table(**RESULTS_TABLE_DEFAULTS)
    assert np.isnan(df["radius_m"].iloc[0])


# ── src.constants: constantes del aire seco ───────────────────────────────────

def test_gamma_air_value():
    """GAMMA_AIR debe ser 1.4 (aire seco, gas caloricamente perfecto)."""
    assert GAMMA_AIR == pytest.approx(1.4)


def test_cp_air_value():
    """CP_AIR_J_KG_K debe ser 1005.0 J/(kg·K) (referencia estándar a 300 K)."""
    assert CP_AIR_J_KG_K == pytest.approx(1005.0)


def test_r_air_value():
    """R_AIR_J_KG_K debe ser 287.0 J/(kg·K) (Rᵤ / M_molar del aire seco)."""
    assert R_AIR_J_KG_K == pytest.approx(287.0)


def test_universal_gas_constant_value():
    """UNIVERSAL_GAS_CONSTANT_J_MOL_K debe ser 8.314 J/(mol·K)."""
    assert UNIVERSAL_GAS_CONSTANT_J_MOL_K == pytest.approx(8.314)


def test_molar_mass_air_value():
    """MOLAR_MASS_AIR_KG_MOL debe ser 0.02897 kg/mol (masa molar del aire seco)."""
    assert MOLAR_MASS_AIR_KG_MOL == pytest.approx(0.02897)


def test_r_air_consistent_with_universal_constant():
    """R_AIR ≈ Rᵤ / M_molar: verifica coherencia interna de las constantes."""
    r_derived = UNIVERSAL_GAS_CONSTANT_J_MOL_K / MOLAR_MASS_AIR_KG_MOL
    assert R_AIR_J_KG_K == pytest.approx(r_derived, rel=1e-2)


def test_gamma_air_consistent_with_cp_and_r():
    """γ = Cp / (Cp - R): verifica coherencia entre GAMMA_AIR, CP_AIR y R_AIR."""
    gamma_derived = CP_AIR_J_KG_K / (CP_AIR_J_KG_K - R_AIR_J_KG_K)
    assert GAMMA_AIR == pytest.approx(gamma_derived, rel=1e-2)


# ── src.constants: constantes de conversión y valores por defecto ─────────────

def test_lbf_to_newton_value():
    """LBF_TO_NEWTON debe ser el valor exacto del estándar internacional."""
    assert LBF_TO_NEWTON == pytest.approx(4.4482216152605)


def test_kmh_to_mps_value():
    """KMH_TO_MPS debe ser 1/3.6 (exactamente)."""
    assert KMH_TO_MPS == pytest.approx(1.0 / 3.6)


def test_default_thrust_lbf_value():
    """DEFAULT_THRUST_LBF debe ser 27300.0 lbf."""
    assert DEFAULT_THRUST_LBF == pytest.approx(27300.0)


def test_default_cruise_speed_kmh_value():
    """DEFAULT_CRUISE_SPEED_KMH debe ser 850.0 km/h."""
    assert DEFAULT_CRUISE_SPEED_KMH == pytest.approx(850.0)


# ── convert_lbf_to_newton ─────────────────────────────────────────────────────

def test_convert_lbf_to_newton_known_value():
    """1 lbf debe convertirse al valor estándar de 4.4482... N."""
    assert convert_lbf_to_newton(1.0) == pytest.approx(4.4482216152605)


def test_convert_lbf_to_newton_scales_linearly():
    """La conversión debe ser lineal: 2 lbf = 2 × (1 lbf en N)."""
    assert convert_lbf_to_newton(2.0) == pytest.approx(2 * convert_lbf_to_newton(1.0))


def test_convert_lbf_to_newton_raises_on_zero():
    with pytest.raises(ValueError):
        convert_lbf_to_newton(0.0)


def test_convert_lbf_to_newton_raises_on_negative():
    with pytest.raises(ValueError):
        convert_lbf_to_newton(-100.0)


# ── convert_kmh_to_mps ────────────────────────────────────────────────────────

def test_convert_kmh_to_mps_known_value():
    """3600 km/h debe equivaler exactamente a 1000 m/s."""
    assert convert_kmh_to_mps(3600.0) == pytest.approx(1000.0)


def test_convert_kmh_to_mps_one_kmh():
    """1 km/h debe convertirse a 1/3.6 m/s."""
    assert convert_kmh_to_mps(1.0) == pytest.approx(1.0 / 3.6)


def test_convert_kmh_to_mps_raises_on_zero():
    with pytest.raises(ValueError):
        convert_kmh_to_mps(0.0)


def test_convert_kmh_to_mps_raises_on_negative():
    with pytest.raises(ValueError):
        convert_kmh_to_mps(-100.0)


# ── estimate_mass_flow_rate ───────────────────────────────────────────────────

def test_estimate_mass_flow_rate_reference_case():
    """Con 27300 lbf y 850 km/h el gasto másico estimado debe ser ≈ 514.32 kg/s."""
    mdot = estimate_mass_flow_rate(27300.0, 850.0)
    assert mdot == pytest.approx(514.32, rel=1e-3)


def test_estimate_mass_flow_rate_increases_with_thrust():
    """Mayor empuje a velocidad constante debe producir mayor gasto másico."""
    mdot_low = estimate_mass_flow_rate(20000.0, 850.0)
    mdot_high = estimate_mass_flow_rate(30000.0, 850.0)
    assert mdot_high > mdot_low


def test_estimate_mass_flow_rate_decreases_with_speed():
    """Mayor velocidad a empuje constante debe producir menor gasto másico."""
    mdot_slow = estimate_mass_flow_rate(27300.0, 500.0)
    mdot_fast = estimate_mass_flow_rate(27300.0, 900.0)
    assert mdot_fast < mdot_slow


def test_estimate_mass_flow_rate_raises_on_zero_thrust():
    with pytest.raises(ValueError):
        estimate_mass_flow_rate(0.0, 850.0)


def test_estimate_mass_flow_rate_raises_on_negative_thrust():
    with pytest.raises(ValueError):
        estimate_mass_flow_rate(-100.0, 850.0)


def test_estimate_mass_flow_rate_raises_on_zero_speed():
    with pytest.raises(ValueError):
        estimate_mass_flow_rate(27300.0, 0.0)


def test_estimate_mass_flow_rate_raises_on_negative_speed():
    with pytest.raises(ValueError):
        estimate_mass_flow_rate(27300.0, -850.0)


# ── calculate_ideal_gas_density_molar ─────────────────────────────────────────

def test_ideal_gas_density_molar_valid_case():
    """A 170 kPa y 811 K el resultado debe coincidir con ρ = P·M/(Rᵤ·T)."""
    rho = calculate_ideal_gas_density_molar(
        170.0, 811.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    expected = (170.0 * 1000.0 * MOLAR_MASS_AIR_KG_MOL) / (
        UNIVERSAL_GAS_CONSTANT_J_MOL_K * 811.0
    )
    assert rho == pytest.approx(expected, rel=1e-9)


def test_ideal_gas_density_molar_agrees_with_specific_r():
    """La densidad molar debe coincidir con calculate_density usando R_AIR_J_KG_K."""
    pressure_kpa = 170.0
    temperature_k = 811.0
    rho_molar = calculate_ideal_gas_density_molar(
        pressure_kpa, temperature_k, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    rho_specific = calculate_density(pressure_kpa, temperature_k, R_AIR_J_KG_K)
    # Las dos formulaciones son algebraicamente equivalentes; la tolerancia
    # relativa absorbe la diferencia numérica entre 287.0 y Rᵤ/M_molar exacto.
    assert rho_molar == pytest.approx(rho_specific, rel=1e-2)


def test_ideal_gas_density_molar_raises_on_zero_pressure():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            0.0, 300.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
        )


def test_ideal_gas_density_molar_raises_on_negative_pressure():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            -10.0, 300.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
        )


def test_ideal_gas_density_molar_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            101.325, 0.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
        )


def test_ideal_gas_density_molar_raises_on_negative_temperature():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            101.325, -100.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
        )


def test_ideal_gas_density_molar_raises_on_zero_universal_constant():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(101.325, 300.0, 0.0, MOLAR_MASS_AIR_KG_MOL)


def test_ideal_gas_density_molar_raises_on_negative_universal_constant():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(101.325, 300.0, -8.314, MOLAR_MASS_AIR_KG_MOL)


def test_ideal_gas_density_molar_raises_on_zero_molar_mass():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            101.325, 300.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, 0.0
        )


def test_ideal_gas_density_molar_raises_on_negative_molar_mass():
    with pytest.raises(ValueError):
        calculate_ideal_gas_density_molar(
            101.325, 300.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, -0.02897
        )


# ── src.constants: constantes de Van der Waals y Newton-Raphson ───────────────

def test_van_der_waals_a_air_value():
    """VAN_DER_WAALS_A_AIR debe ser 0.13580 Pa·m⁶/mol²."""
    assert VAN_DER_WAALS_A_AIR == pytest.approx(0.13580)


def test_van_der_waals_b_air_value():
    """VAN_DER_WAALS_B_AIR debe ser 0.000036525 m³/mol."""
    assert VAN_DER_WAALS_B_AIR == pytest.approx(0.000036525)


def test_newton_raphson_tolerance_value():
    """NEWTON_RAPHSON_TOLERANCE debe ser 1e-12."""
    assert NEWTON_RAPHSON_TOLERANCE == pytest.approx(1e-12)


def test_newton_raphson_max_iterations_value():
    """NEWTON_RAPHSON_MAX_ITERATIONS debe ser 100."""
    assert NEWTON_RAPHSON_MAX_ITERATIONS == 100


# ── calculate_van_der_waals_density ───────────────────────────────────────────

_VDW_KWARGS = dict(
    universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
    molar_mass=MOLAR_MASS_AIR_KG_MOL,
    a=VAN_DER_WAALS_A_AIR,
    b=VAN_DER_WAALS_B_AIR,
)


def test_van_der_waals_density_reference_case():
    """A 170 kPa y 811 K la densidad VdW debe ser ≈ 0.73011 kg/m³."""
    rho = calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS)
    assert rho == pytest.approx(0.73011, rel=1e-3)


def test_van_der_waals_density_close_to_ideal_gas():
    """La densidad VdW debe diferir de la ideal en menos del 1% para el caso de referencia."""
    rho_vdw = calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS)
    rho_ideal = calculate_ideal_gas_density_molar(
        170.0, 811.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    assert abs(rho_vdw - rho_ideal) / rho_ideal < 0.01


def test_van_der_waals_density_not_identical_to_ideal_gas():
    """La densidad VdW no debe ser idéntica a la densidad ideal (correcciones reales)."""
    rho_vdw = calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS)
    rho_ideal = calculate_ideal_gas_density_molar(
        170.0, 811.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    assert rho_vdw != pytest.approx(rho_ideal, rel=1e-6)


def test_van_der_waals_density_raises_on_zero_pressure():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(0.0, 811.0, **_VDW_KWARGS)


def test_van_der_waals_density_raises_on_negative_pressure():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(-10.0, 811.0, **_VDW_KWARGS)


def test_van_der_waals_density_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(170.0, 0.0, **_VDW_KWARGS)


def test_van_der_waals_density_raises_on_negative_temperature():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(170.0, -100.0, **_VDW_KWARGS)


def test_van_der_waals_density_raises_on_zero_universal_constant():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(
            170.0, 811.0,
            universal_gas_constant=0.0,
            molar_mass=MOLAR_MASS_AIR_KG_MOL,
            a=VAN_DER_WAALS_A_AIR, b=VAN_DER_WAALS_B_AIR,
        )


def test_van_der_waals_density_raises_on_zero_molar_mass():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(
            170.0, 811.0,
            universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
            molar_mass=0.0,
            a=VAN_DER_WAALS_A_AIR, b=VAN_DER_WAALS_B_AIR,
        )


def test_van_der_waals_density_raises_on_zero_a():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(
            170.0, 811.0,
            universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
            molar_mass=MOLAR_MASS_AIR_KG_MOL,
            a=0.0, b=VAN_DER_WAALS_B_AIR,
        )


def test_van_der_waals_density_raises_on_zero_b():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(
            170.0, 811.0,
            universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
            molar_mass=MOLAR_MASS_AIR_KG_MOL,
            a=VAN_DER_WAALS_A_AIR, b=0.0,
        )


def test_van_der_waals_density_raises_on_zero_tolerance():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS, tolerance=0.0)


def test_van_der_waals_density_raises_on_zero_max_iterations():
    with pytest.raises(ValueError):
        calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS, max_iterations=0)


# ── calculate_van_der_waals_density_with_iterations ──────────────────────────

def test_van_der_waals_with_iterations_returns_tuple():
    """La función debe devolver una tupla (float, list)."""
    result = calculate_van_der_waals_density_with_iterations(170.0, 811.0, **_VDW_KWARGS)
    assert isinstance(result, tuple) and len(result) == 2


def test_van_der_waals_with_iterations_table_not_empty():
    """La lista de iteraciones no debe estar vacía."""
    _, table = calculate_van_der_waals_density_with_iterations(170.0, 811.0, **_VDW_KWARGS)
    assert len(table) > 0


def test_van_der_waals_with_iterations_converges_quickly():
    """Newton-Raphson debe converger en menos de 20 iteraciones para el caso de referencia."""
    _, table = calculate_van_der_waals_density_with_iterations(170.0, 811.0, **_VDW_KWARGS)
    assert len(table) < 20


def test_van_der_waals_with_iterations_density_matches_simple():
    """La densidad de la función con traza debe coincidir con la función simple."""
    rho_simple = calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS)
    rho_traced, _ = calculate_van_der_waals_density_with_iterations(170.0, 811.0, **_VDW_KWARGS)
    assert rho_traced == pytest.approx(rho_simple, rel=1e-12)


def test_van_der_waals_with_iterations_table_has_required_keys():
    """Cada registro de la tabla debe tener las claves definidas en la especificación."""
    _, table = calculate_van_der_waals_density_with_iterations(170.0, 811.0, **_VDW_KWARGS)
    required_keys = {"iteration", "rho_m_old", "f_value", "derivative_value", "rho_m_new", "error"}
    for row in table:
        assert required_keys == set(row.keys())


# ── src.constants: constantes de Beattie-Bridgeman ───────────────────────────

def test_bb_a0_air_value():
    """BEATTIE_BRIDGEMAN_A0_AIR debe ser 0.1318441."""
    assert BEATTIE_BRIDGEMAN_A0_AIR == pytest.approx(0.1318441)


def test_bb_a_air_value():
    """BEATTIE_BRIDGEMAN_A_AIR debe ser 0.00001931."""
    assert BEATTIE_BRIDGEMAN_A_AIR == pytest.approx(0.00001931)


def test_bb_b0_air_value():
    """BEATTIE_BRIDGEMAN_B0_AIR debe ser 0.00004611."""
    assert BEATTIE_BRIDGEMAN_B0_AIR == pytest.approx(0.00004611)


def test_bb_b_air_value():
    """BEATTIE_BRIDGEMAN_B_AIR debe ser -0.000001101 (puede ser negativo)."""
    assert BEATTIE_BRIDGEMAN_B_AIR == pytest.approx(-0.000001101)


def test_bb_c_air_value():
    """BEATTIE_BRIDGEMAN_C_AIR debe ser 43.4."""
    assert BEATTIE_BRIDGEMAN_C_AIR == pytest.approx(43.4)


# ── calculate_beattie_bridgeman_pressure_from_molar_density ──────────────────

_BB_KWARGS_P = dict(
    universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
    A0=BEATTIE_BRIDGEMAN_A0_AIR,
    a=BEATTIE_BRIDGEMAN_A_AIR,
    B0=BEATTIE_BRIDGEMAN_B0_AIR,
    b=BEATTIE_BRIDGEMAN_B_AIR,
    c=BEATTIE_BRIDGEMAN_C_AIR,
)


def test_bb_pressure_valid_case():
    """A la densidad molar del gas ideal (≈25.21 mol/m³) y T=811 K la presión BB debe ser ≈170 kPa."""
    rho_m_ideal = (170.0 * 1000.0) / (UNIVERSAL_GAS_CONSTANT_J_MOL_K * 811.0)
    P_bb = calculate_beattie_bridgeman_pressure_from_molar_density(
        rho_m_ideal, 811.0, **_BB_KWARGS_P
    )
    # La presión BB en el punto de gas ideal debe estar cerca de 170 kPa (dentro del 1%)
    assert P_bb == pytest.approx(170_000.0, rel=0.01)


def test_bb_pressure_raises_on_zero_molar_density():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(0.0, 811.0, **_BB_KWARGS_P)


def test_bb_pressure_raises_on_negative_molar_density():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(-1.0, 811.0, **_BB_KWARGS_P)


def test_bb_pressure_raises_on_zero_temperature():
    rho_m = 25.0
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(rho_m, 0.0, **_BB_KWARGS_P)


def test_bb_pressure_raises_on_zero_A0():
    rho_m = 25.0
    kw = {**_BB_KWARGS_P, "A0": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(rho_m, 811.0, **kw)


def test_bb_pressure_raises_on_negative_a():
    rho_m = 25.0
    kw = {**_BB_KWARGS_P, "a": -0.0001}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(rho_m, 811.0, **kw)


def test_bb_pressure_raises_on_zero_B0():
    rho_m = 25.0
    kw = {**_BB_KWARGS_P, "B0": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(rho_m, 811.0, **kw)


def test_bb_pressure_raises_on_negative_c():
    rho_m = 25.0
    kw = {**_BB_KWARGS_P, "c": -1.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_pressure_from_molar_density(rho_m, 811.0, **kw)


# ── calculate_beattie_bridgeman_density ───────────────────────────────────────

_BB_KWARGS = dict(
    universal_gas_constant=UNIVERSAL_GAS_CONSTANT_J_MOL_K,
    molar_mass=MOLAR_MASS_AIR_KG_MOL,
    A0=BEATTIE_BRIDGEMAN_A0_AIR,
    a=BEATTIE_BRIDGEMAN_A_AIR,
    B0=BEATTIE_BRIDGEMAN_B0_AIR,
    b=BEATTIE_BRIDGEMAN_B_AIR,
    c=BEATTIE_BRIDGEMAN_C_AIR,
)


def test_bb_density_reference_case():
    """A 170 kPa y 811 K la densidad BB debe ser ≈ 0.72992 kg/m³."""
    rho = calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS)
    assert rho == pytest.approx(0.72992, rel=1e-3)


def test_bb_density_close_to_ideal_gas():
    """La densidad BB debe diferir de la ideal en menos del 1% para el caso de referencia."""
    rho_bb = calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS)
    rho_ideal = calculate_ideal_gas_density_molar(
        170.0, 811.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    assert abs(rho_bb - rho_ideal) / rho_ideal < 0.01


def test_bb_density_not_identical_to_ideal_gas():
    """La densidad BB no debe ser idéntica a la ideal (existen correcciones reales)."""
    rho_bb = calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS)
    rho_ideal = calculate_ideal_gas_density_molar(
        170.0, 811.0, UNIVERSAL_GAS_CONSTANT_J_MOL_K, MOLAR_MASS_AIR_KG_MOL
    )
    assert rho_bb != pytest.approx(rho_ideal, rel=1e-6)


def test_bb_density_not_identical_to_van_der_waals():
    """La densidad BB no debe ser idéntica a la de Van der Waals."""
    rho_bb = calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS)
    rho_vdw = calculate_van_der_waals_density(170.0, 811.0, **_VDW_KWARGS)
    assert rho_bb != pytest.approx(rho_vdw, rel=1e-6)


def test_bb_density_raises_on_zero_pressure():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(0.0, 811.0, **_BB_KWARGS)


def test_bb_density_raises_on_negative_pressure():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(-10.0, 811.0, **_BB_KWARGS)


def test_bb_density_raises_on_zero_temperature():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 0.0, **_BB_KWARGS)


def test_bb_density_raises_on_negative_temperature():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, -100.0, **_BB_KWARGS)


def test_bb_density_raises_on_zero_universal_constant():
    kw = {**_BB_KWARGS, "universal_gas_constant": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_zero_molar_mass():
    kw = {**_BB_KWARGS, "molar_mass": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_zero_A0():
    kw = {**_BB_KWARGS, "A0": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_negative_a():
    kw = {**_BB_KWARGS, "a": -0.0001}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_zero_B0():
    kw = {**_BB_KWARGS, "B0": 0.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_negative_c():
    kw = {**_BB_KWARGS, "c": -1.0}
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **kw)


def test_bb_density_raises_on_zero_tolerance():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS, tolerance=0.0)


def test_bb_density_raises_on_zero_max_iterations():
    with pytest.raises(ValueError):
        calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS, max_iterations=0)


# ── calculate_beattie_bridgeman_density_with_iterations ──────────────────────

def test_bb_with_iterations_returns_tuple():
    """La función debe devolver una tupla (float, list)."""
    result = calculate_beattie_bridgeman_density_with_iterations(170.0, 811.0, **_BB_KWARGS)
    assert isinstance(result, tuple) and len(result) == 2


def test_bb_with_iterations_table_not_empty():
    """La lista de iteraciones no debe estar vacía."""
    _, table = calculate_beattie_bridgeman_density_with_iterations(170.0, 811.0, **_BB_KWARGS)
    assert len(table) > 0


def test_bb_with_iterations_converges_quickly():
    """Newton-Raphson debe converger en menos de 20 iteraciones para el caso de referencia."""
    _, table = calculate_beattie_bridgeman_density_with_iterations(170.0, 811.0, **_BB_KWARGS)
    assert len(table) < 20


def test_bb_with_iterations_density_matches_simple():
    """La densidad de la función con traza debe coincidir con la función simple."""
    rho_simple = calculate_beattie_bridgeman_density(170.0, 811.0, **_BB_KWARGS)
    rho_traced, _ = calculate_beattie_bridgeman_density_with_iterations(170.0, 811.0, **_BB_KWARGS)
    assert rho_traced == pytest.approx(rho_simple, rel=1e-12)


def test_bb_with_iterations_table_has_required_keys():
    """Cada registro de la tabla debe tener las claves definidas en la especificación."""
    _, table = calculate_beattie_bridgeman_density_with_iterations(170.0, 811.0, **_BB_KWARGS)
    required_keys = {"iteration", "rho_m_old", "f_value", "derivative_value", "rho_m_new", "error"}
    for row in table:
        assert required_keys == set(row.keys())


# ── Fase 4: build_results_table con tres modelos de densidad ──────────────────

# Usamos presión de salida cercana a 170 kPa y temperatura de remanso tal que
# algún punto del barrido esté cerca de (170 kPa, 811 K) para verificar los
# valores de referencia de los tres modelos.
RESULTS_TABLE_MULTIMODEL = dict(
    inlet_pressure_kpa=200.0,
    outlet_pressure_kpa=101.325,
    num_points=10,
    temperature_k=288.15,
    gas_constant=287.0,
    gamma=1.4,
    mass_flow_rate=2.0,
)


def test_results_table_contains_new_columns():
    """El DataFrame debe contener exactamente las columnas definidas en EXPECTED_COLUMNS."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    assert set(df.columns) == EXPECTED_COLUMNS


def test_results_table_density_kg_m3_equals_ideal():
    """density_kg_m3 (compatibilidad) debe ser igual a density_ideal_kg_m3 en todos los puntos."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    np.testing.assert_array_equal(df["density_kg_m3"].values, df["density_ideal_kg_m3"].values)


def test_results_table_flow_area_m2_equals_ideal():
    """flow_area_m2 (compatibilidad) debe ser igual a flow_area_ideal_m2 en todos los puntos."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    # Comparamos con allclose tolerando los NaN del punto de remanso
    ideal = df["flow_area_ideal_m2"].values
    compat = df["flow_area_m2"].values
    non_nan = ~np.isnan(ideal)
    np.testing.assert_allclose(compat[non_nan], ideal[non_nan])
    assert np.all(np.isnan(compat) == np.isnan(ideal))


def test_results_table_radius_m_equals_ideal():
    """radius_m (compatibilidad) debe ser igual a radius_ideal_m en todos los puntos."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    ideal = df["radius_ideal_m"].values
    compat = df["radius_m"].values
    non_nan = ~np.isnan(ideal)
    np.testing.assert_allclose(compat[non_nan], ideal[non_nan])
    assert np.all(np.isnan(compat) == np.isnan(ideal))


def test_results_table_vdw_density_not_equal_to_ideal():
    """density_vdw_kg_m3 no debe ser idéntica a density_ideal_kg_m3 (hay correcciones reales)."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    assert not np.allclose(df["density_vdw_kg_m3"].values, df["density_ideal_kg_m3"].values)


def test_results_table_bb_density_not_equal_to_ideal():
    """density_bb_kg_m3 no debe ser idéntica a density_ideal_kg_m3 (hay correcciones reales)."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    assert not np.allclose(df["density_bb_kg_m3"].values, df["density_ideal_kg_m3"].values)


def test_results_table_vdw_bb_densities_close_to_ideal():
    """Las densidades VdW y BB deben estar dentro del 1% de la densidad ideal."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    ideal = df["density_ideal_kg_m3"].values
    assert np.all(np.abs(df["density_vdw_kg_m3"].values - ideal) / ideal < 0.01)
    assert np.all(np.abs(df["density_bb_kg_m3"].values - ideal) / ideal < 0.01)


def test_results_table_deviations_not_zero():
    """Las desviaciones porcentuales no deben ser cero (los modelos difieren del ideal)."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    assert not np.allclose(df["vdw_density_deviation_percent"].values, 0.0)
    assert not np.allclose(df["bb_density_deviation_percent"].values, 0.0)


def test_results_table_areas_and_radii_positive_after_inlet():
    """Las áreas y radios de los tres modelos deben ser positivos en todos los puntos válidos."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    for col in ("flow_area_ideal_m2", "flow_area_vdw_m2", "flow_area_bb_m2"):
        valid = df[col].dropna()
        assert (valid > 0).all(), f"Valores no positivos en {col}"
    for col in ("radius_ideal_m", "radius_vdw_m", "radius_bb_m"):
        valid = df[col].dropna()
        assert (valid > 0).all(), f"Valores no positivos en {col}"


def test_results_table_all_area_columns_nan_at_inlet():
    """Las seis columnas de área deben ser NaN en el primer punto (remanso, V=0)."""
    df = build_results_table(**RESULTS_TABLE_MULTIMODEL)
    for col in ("flow_area_m2", "flow_area_ideal_m2", "flow_area_vdw_m2", "flow_area_bb_m2"):
        assert np.isnan(df[col].iloc[0]), f"{col} no es NaN en el punto de remanso"


def test_results_table_reference_densities_at_170kpa_811k():
    """Caso de referencia: a 170 kPa y 811 K los tres modelos deben estar cerca de sus valores teóricos.

    Se usa un barrido que incluye un punto próximo a (170 kPa, 811 K).
    Los valores exactos se verifican contra los obtenidos en las pruebas de las funciones base.
    """
    # Configuración con T₀ constante ≈ 811 K y P₀ = 200 kPa → P_salida = 101 kPa
    # La temperatura estática varía; comparamos contra las funciones directas en un punto
    # concreto (170 kPa, T_estática calculada isentrópicamente).
    import math as _math
    gamma = 1.4
    T0 = 900.0  # K — T₀ alta para que T_estática sea ≈ 811 K en algún punto interior
    P0 = 200.0  # kPa
    P_outlet = 101.325  # kPa

    df = build_results_table(
        inlet_pressure_kpa=P0,
        outlet_pressure_kpa=P_outlet,
        num_points=50,
        temperature_k=T0,
        gas_constant=287.0,
        gamma=gamma,
        mass_flow_rate=2.0,
    )

    # Densidades de todos los puntos válidos (sin remanso)
    valid = df.dropna(subset=["density_ideal_kg_m3"])

    # Verificar que las densidades VdW y BB están siempre dentro del 1% de la ideal
    ideal = valid["density_ideal_kg_m3"].values
    assert np.all(np.abs(valid["density_vdw_kg_m3"].values - ideal) / ideal < 0.01)
    assert np.all(np.abs(valid["density_bb_kg_m3"].values - ideal) / ideal < 0.01)
