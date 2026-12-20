"""Electrical calculation engine for ElecBE Studio

Deterministic, testable electrical calculations for Belgian residential installations.
All calculations follow physical laws and documented formulas.
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import math


class ConnectionType(Enum):
    SINGLE_PHASE_230 = "single_phase_230"
    THREE_PHASE_3x230 = "three_phase_3x230"
    THREE_PHASE_3x400_N = "three_phase_3x400_n"


class CircuitUsage(Enum):
    LIGHTING = "lighting"
    SOCKETS = "sockets"
    MIXED = "mixed"
    OVEN = "oven"
    COOKTOP = "cooktop"
    WASHING_MACHINE = "washing_machine"
    DRYER = "dryer"
    DISHWASHER = "dishwasher"
    HEATING = "heating"
    WATER_HEATER = "water_heater"
    HEAT_PUMP = "heat_pump"
    VENTILATION = "ventilation"
    SOLAR = "solar"
    BATTERY = "battery"
    EV_CHARGER = "ev_charger"
    SHUTTERS = "shutters"
    OUTDOOR = "outdoor"
    CUSTOM = "custom"


@dataclass
class CalculationResult:
    """Result of an electrical calculation with full traceability"""
    formula: str
    inputs: Dict
    result: float
    unit: str
    hypotheses: List[str]
    limits: List[str]
    missing_data: List[str]
    is_definitive: bool


@dataclass
class VoltageDropResult:
    voltage_drop_percent: float
    voltage_drop_volts: float
    is_acceptable: bool  # < 3% for lighting, < 5% for sockets per RGIE
    min_cross_section: float


class ElectricalEngine:
    """Core electrical calculation engine"""

    # RGIE voltage drop limits (percentage)
    VOLTAGE_DROP_LIGHTING_MAX = 3.0
    VOLTAGE_DROP_SOCKETS_MAX = 5.0

    # Standard cable cross-sections (mm²) for Belgium
    STANDARD_CROSS_SECTIONS = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50]

    # Max current per cross-section (A) for typical installation methods
    # Based on NBN 61439 and common Belgian practice
    AMPACITY_TABLE = {
        1.5: 16,
        2.5: 20,
        4: 25,
        6: 32,
        10: 50,
        16: 63,
        25: 80,
        35: 100,
        50: 125,
    }

    @staticmethod
    def calculate_current_single_phase(power_watts: float, voltage: float = 230, power_factor: float = 1.0) -> CalculationResult:
        """Calculate current for single-phase circuit: I = P / (U × cos φ)"""
        if power_factor <= 0:
            return CalculationResult(
                formula="I = P / (U × cos φ)",
                inputs={"power": power_watts, "voltage": voltage, "power_factor": power_factor},
                result=0,
                unit="A",
                hypotheses=[],
                limits=["Power factor must be > 0"],
                missing_data=["Valid power factor"],
                is_definitive=False,
            )
        current = power_watts / (voltage * power_factor)
        return CalculationResult(
            formula="I = P / (U × cos φ)",
            inputs={"power": power_watts, "voltage": voltage, "power_factor": power_factor},
            result=round(current, 2),
            unit="A",
            hypotheses=["Single-phase 230V", f"Power factor = {power_factor}"],
            limits=[],
            missing_data=[],
            is_definitive=True,
        )

    @staticmethod
    def calculate_current_three_phase(power_watts: float, voltage: float = 400, power_factor: float = 1.0) -> CalculationResult:
        """Calculate current for three-phase circuit: I = P / (√3 × U × cos φ)"""
        if power_factor <= 0:
            return CalculationResult(
                formula="I = P / (√3 × U × cos φ)",
                inputs={"power": power_watts, "voltage": voltage, "power_factor": power_factor},
                result=0,
                unit="A",
                hypotheses=[],
                limits=["Power factor must be > 0"],
                missing_data=["Valid power factor"],
                is_definitive=False,
            )
        current = power_watts / (math.sqrt(3) * voltage * power_factor)
        return CalculationResult(
            formula="I = P / (√3 × U × cos φ)",
            inputs={"power": power_watts, "voltage": voltage, "power_factor": power_factor},
            result=round(current, 2),
            unit="A",
            hypotheses=["Three-phase", f"Voltage = {voltage}V", f"Power factor = {power_factor}"],
            limits=[],
            missing_data=[],
            is_definitive=True,
        )

    @staticmethod
    def calculate_voltage_drop(
        current: float,
        length: float,
        cross_section: float,
        voltage: float = 230,
        phases: int = 1,
        cable_type: str = "cu",
    ) -> VoltageDropResult:
        """
        Calculate voltage drop: ΔU = (2 × L × I × ρ) / S  (single-phase)
        ΔU = (√3 × L × I × ρ) / S  (three-phase)
        ρ (copper) = 0.0175 Ω·mm²/m
        """
        rho = 0.0175  # copper resistivity in Ω·mm²/m
        if phases == 1:
            drop_volts = (2 * length * current * rho) / cross_section
        else:
            drop_volts = (math.sqrt(3) * length * current * rho) / cross_section
        drop_percent = (drop_volts / voltage) * 100
        return VoltageDropResult(
            voltage_drop_percent=round(drop_percent, 2),
            voltage_drop_volts=round(drop_volts, 2),
            is_acceptable=drop_percent < ElectricalEngine.VOLTAGE_DROP_SOCKETS_MAX,
            min_cross_section=cross_section,
        )

    @staticmethod
    def recommend_cross_section(current: float, length: float, voltage: float = 230, max_drop_percent: float = 3.0) -> Dict:
        """
        Recommend minimum cable cross-section based on current and acceptable voltage drop.
        Returns the smallest standard cross-section that keeps voltage drop below limit.
        """
        rho = 0.0175
        for section in ElectricalEngine.STANDARD_CROSS_SECTIONS:
            # Check ampacity
            if section in ElectricalEngine.AMPACITY_TABLE:
                if ElectricalEngine.AMPACITY_TABLE[section] < current:
                    continue
            # Check voltage drop
            drop = ElectricalEngine.calculate_voltage_drop(current, length, section, voltage)
            if drop.voltage_drop_percent <= max_drop_percent:
                return {
                    "cross_section": section,
                    "ampacity": ElectricalEngine.AMPACITY_TABLE.get(section, 0),
                    "voltage_drop_percent": drop.voltage_drop_percent,
                    "is_suitable": True,
                }
        return {
            "cross_section": max(ElectricalEngine.STANDARD_CROSS_SECTIONS),
            "ampacity": ElectricalEngine.AMPACITY_TABLE.get(max(ElectricalEngine.STANDARD_CROSS_SECTIONS), 0),
            "voltage_drop_percent": None,
            "is_suitable": False,
            "warning": "No standard cross-section meets requirements. Consult a professional.",
        }

    @staticmethod
    def check_protection_compatibility(cable_cross_section: float, breaker_rating: float) -> Dict:
        """
        Check that breaker rating is compatible with cable cross-section.
        The breaker must protect the cable: I_breaker ≤ I_zip(cable)
        """
        ampacity = ElectricalEngine.AMPACITY_TABLE.get(cable_cross_section, 0)
        is_compatible = breaker_rating <= ampacity
        return {
            "cable_cross_section": cable_cross_section,
            "cable_ampacity": ampacity,
            "breaker_rating": breaker_rating,
            "is_compatible": is_compatible,
            "warning": None if is_compatible else f"Breaker ({breaker_rating}A) exceeds cable ampacity ({ampacity}A)",
        }

    @staticmethod
    def calculate_panel_load(panel_circuits: List[Dict]) -> CalculationResult:
        """Calculate total load on an electrical panel"""
        total_power = sum(c.get("power", 0) for c in panel_circuits)
        return CalculationResult(
            formula="P_total = Σ P_circuit",
            inputs={"circuits": len(panel_circuits)},
            result=total_power,
            unit="W",
            hypotheses=[],
            limits=[],
            missing_data=[],
            is_definitive=True,
        )

    @staticmethod
    def balance_phases(circuits: List[Dict], connection_type: ConnectionType) -> Dict:
        """Distribute single-phase circuits across phases for balancing"""
        if connection_type == ConnectionType.SINGLE_PHASE_230:
            return {"phases": {"L": sum(c.get("power", 0) for c in circuits)}}
        
        phase_loads = {"L1": 0, "L2": 0, "L3": 0}
        for circuit in circuits:
            phase = circuit.get("phase", "L1")
            if phase in phase_loads:
                phase_loads[phase] += circuit.get("power", 0)
        
        total = sum(phase_loads.values())
        avg = total / 3 if total > 0 else 0
        max_deviation = max(abs(v - avg) for v in phase_loads.values()) if total > 0 else 0
        
        return {
            "phase_loads": phase_loads,
            "total_power": total,
            "average_per_phase": round(avg, 2),
            "max_deviation_percent": round((max_deviation / avg * 100) if avg > 0 else 0, 2),
            "is_balanced": max_deviation / avg < 0.2 if avg > 0 else True,  # < 20% deviation
        }

    @staticmethod
    def calculate_modules(position_start: int, position_end: int) -> int:
        """Calculate number of modular units between two positions"""
        return abs(position_end - position_start) + 1
