"""Tests for electrical engine"""
import pytest
import math
from electrical_engine import ElectricalEngine, ConnectionType


def test_current_single_phase():
    result = ElectricalEngine.calculate_current_single_phase(2300, 230, 1.0)
    assert result.result == 10.0
    assert result.unit == "A"
    assert result.is_definitive == True


def test_current_single_phase_with_power_factor():
    result = ElectricalEngine.calculate_current_single_phase(2300, 230, 0.8)
    expected = 2300 / (230 * 0.8)
    assert abs(result.result - expected) < 0.01


def test_current_three_phase():
    result = ElectricalEngine.calculate_current_three_phase(12000, 400, 1.0)
    expected = 12000 / (math.sqrt(3) * 400)
    assert abs(result.result - expected) < 0.01


def test_current_invalid_power_factor():
    result = ElectricalEngine.calculate_current_single_phase(2300, 230, 0)
    assert result.is_definitive == False
    assert len(result.missing_data) > 0


def test_voltage_drop_single_phase():
    result = ElectricalEngine.calculate_voltage_drop(16, 20, 2.5, 230, 1)
    assert result.voltage_drop_percent > 0
    assert result.voltage_drop_volts > 0


def test_voltage_drop_three_phase():
    result = ElectricalEngine.calculate_voltage_drop(16, 20, 2.5, 400, 3)
    assert result.voltage_drop_percent > 0


def test_recommend_cross_section():
    result = ElectricalEngine.recommend_cross_section(16, 20, 230, 3.0)
    assert result["is_suitable"] == True
    assert result["cross_section"] >= 2.5


def test_protection_compatibility():
    result = ElectricalEngine.check_protection_compatibility(2.5, 16)
    assert result["is_compatible"] == True
    
    result = ElectricalEngine.check_protection_compatibility(1.5, 20)
    assert result["is_compatible"] == False
    assert result["warning"] is not None


def test_panel_load():
    circuits = [
        {"power": 1000},
        {"power": 2000},
        {"power": 500},
    ]
    result = ElectricalEngine.calculate_panel_load(circuits)
    assert result.result == 3500


def test_balance_phases_single():
    circuits = [{"power": 1000}, {"power": 2000}]
    result = ElectricalEngine.balance_phases(circuits, ConnectionType.SINGLE_PHASE_230)
    assert result["phases"]["L"] == 3000


def test_balance_phases_three():
    circuits = [
        {"power": 1000, "phase": "L1"},
        {"power": 2000, "phase": "L2"},
        {"power": 1500, "phase": "L3"},
    ]
    result = ElectricalEngine.balance_phases(circuits, ConnectionType.THREE_PHASE_3x400_N)
    assert result["phase_loads"]["L1"] == 1000
    assert result["phase_loads"]["L2"] == 2000
    assert result["phase_loads"]["L3"] == 1500


def test_calculate_modules():
    assert ElectricalEngine.calculate_modules(1, 5) == 5
    assert ElectricalEngine.calculate_modules(5, 1) == 5
