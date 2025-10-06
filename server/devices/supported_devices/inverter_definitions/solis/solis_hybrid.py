from ....profile_keys import (
    ProtocolKey,
    ProfileKey,
    RegistersKey,
    FunctionCodeKey,
    DataTypeKey,
    EndiannessKey,
)
from ...profile import ModbusProfile
from .definitions import solis_complete_profile
from ....common.types import ModbusDevice
from ...data_models import DERData, PVData, BatteryData, MeterData
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MANUFACTURER = "Solis"


class SolisHybridProfile(ModbusProfile):
    def __init__(self):
        super().__init__(solis_hybrid_profile)

    def profile_is_valid(self, device: ModbusDevice) -> bool:
        return True

    def harvest_to_ders(self, payload: dict) -> DERData:
        """Decode raw register values into three sections: PV, Battery, Meter"""
        if not payload:
            return DERData()

        decode = self.create_decoder(payload, solis_complete_profile[ProfileKey.REGISTERS])

        # Initialize data structures
        pv = PVData()
        pv.make = MANUFACTURER
        
        battery = BatteryData()
        battery.make = MANUFACTURER
        
        meter = MeterData()
        meter.make = MANUFACTURER

        # === PV SECTION ===
        # DC Power (negative for generation)
        val = decode(33057)
        if val is not None and isinstance(val, (int, float)):
            pv.W = val * -1

        # MPPT1
        mppt1_voltage = decode(33049)
        mppt1_current = decode(33050)
        if mppt1_voltage is not None and isinstance(mppt1_voltage, (int, float)):
            pv.mppt1_V = mppt1_voltage
        if mppt1_current is not None and isinstance(mppt1_current, (int, float)):
            pv.mppt1_A = mppt1_current

        # MPPT2
        mppt2_voltage = decode(33051)
        mppt2_current = decode(33052)
        if mppt2_voltage is not None and isinstance(mppt2_voltage, (int, float)):
            pv.mppt2_V = mppt2_voltage
        if mppt2_current is not None and isinstance(mppt2_current, (int, float)):
            pv.mppt2_A = mppt2_current

        # Inverter temperature
        val = decode(33093)
        if val is not None and isinstance(val, (int, float)):
            pv.heatsink_C = val

        # Total generation energy (convert kWh to Wh)
        val = decode(33029)
        if val is not None and isinstance(val, (int, float)):
            pv.total_generation_Wh = int(val * 1000)

        # === BATTERY SECTION ===
        # Battery voltage
        val = decode(33133)
        if val is not None and isinstance(val, (int, float)):
            battery.V = val

        # Battery current (negative for charging, positive for discharging)
        val = decode(33134)
        if val is not None and isinstance(val, (int, float)):
            battery.A = val

        # Battery power (negative for charging, positive for discharging)
        val = decode(33149)
        if val is not None and isinstance(val, (int, float)):
            battery.W = val

        # Battery SoC (convert percentage to fraction)
        val = decode(33139)
        if val is not None and isinstance(val, (int, float)):
            battery.SoC_nom_fract = val / 100.0
            
        # Battery temperature
        val = decode(33096)
        if val is not None and isinstance(val, (int, float)):
            battery.heatsink_C = val
            
        # Battery total charge energy (convert kWh to Wh)
        val = decode(33161)
        if val is not None and isinstance(val, (int, float)):
            battery.total_charge_Wh = int(val * 1000)
            
        # Battery total discharge energy (convert kWh to Wh)
        val = decode(33165)
        if val is not None and isinstance(val, (int, float)):
            battery.total_discharge_Wh = int(val * 1000)

        # === METER SECTION ===
        # Grid frequency
        val = decode(33282)
        if val is not None and isinstance(val, (int, float)):
            meter.Hz = val

        # Total AC active power (grid connection)
        power_a = decode(33257)
        power_b = decode(33259)
        power_c = decode(33261)
        
        # Calculate total power if all phases are valid
        if (power_a is not None and isinstance(power_a, (int, float)) and
            power_b is not None and isinstance(power_b, (int, float)) and
            power_c is not None and isinstance(power_c, (int, float))):
            val = power_a + power_b + power_c
            meter.W = val * -1  # Solis has negative for import, positive for export, so we flip

        # Phase A voltage and current
        l1_voltage = decode(33251)
        l1_current = decode(33252)
        if l1_voltage is not None and isinstance(l1_voltage, (int, float)):
            meter.L1_V = l1_voltage
        if l1_current is not None and isinstance(l1_current, (int, float)):
            meter.L1_A = l1_current
            
        # Phase B voltage and current
        l2_voltage = decode(33253)
        l2_current = decode(33254)
        if l2_voltage is not None and isinstance(l2_voltage, (int, float)):
            meter.L2_V = l2_voltage
        if l2_current is not None and isinstance(l2_current, (int, float)):
            meter.L2_A = l2_current

        # Phase C voltage and current
        l3_voltage = decode(33255)
        l3_current = decode(33256)
        if l3_voltage is not None and isinstance(l3_voltage, (int, float)):
            meter.L3_V = l3_voltage
        if l3_current is not None and isinstance(l3_current, (int, float)):
            meter.L3_A = l3_current

        # Energy totals
        val = decode(33283) 
        meter.total_import_Wh = int(val) * 1000 if val is not None else None

        val = decode(33285)
        meter.total_export_Wh = int(val) * 1000 if val is not None else None

        # Phase powers (calculated from voltage and current)
        if l1_voltage is not None and l1_current is not None:
            if isinstance(l1_voltage, (int, float)) and isinstance(l1_current, (int, float)):
                meter.L1_W = l1_voltage * l1_current
        if l2_voltage is not None and l2_current is not None:
            if isinstance(l2_voltage, (int, float)) and isinstance(l2_current, (int, float)):
                meter.L2_W = l2_voltage * l2_current
        if l3_voltage is not None and l3_current is not None:
            if isinstance(l3_voltage, (int, float)) and isinstance(l3_current, (int, float)):
                meter.L3_W = l3_voltage * l3_current

        # Build result with only populated sections
        result = DERData()
        
        # Include PV data if any fields are populated (excluding type and make)
        if any(getattr(pv, f) is not None for f in pv.__dataclass_fields__ if f not in ['type', 'make']):
            result.pv = pv

        # Include Battery data if any fields are populated (excluding type and make)
        if any(getattr(battery, f) is not None for f in battery.__dataclass_fields__ if f not in ['type', 'make']):
            result.battery = battery

        # Include Meter data if any fields are populated (excluding type and make)
        if any(getattr(meter, f) is not None for f in meter.__dataclass_fields__ if f not in ['type', 'make']):
            result.meter = meter

        return result


solis_hybrid_profile = {
    ProfileKey.NAME: "solis_hybrid",
    ProfileKey.MAKER: "Solis",
    ProfileKey.VERSION: "v1",
    ProfileKey.VERBOSE_ALWAYS: True,
    ProfileKey.DISPLAY_NAME: "Solis Hybrid",
    ProfileKey.PROTOCOL: ProtocolKey.MODBUS,
    ProfileKey.DESCRIPTION: "Solis inverter profile",
    ProfileKey.SN: {
        RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
        RegistersKey.START_REGISTER: 33004,
        RegistersKey.NUM_OF_REGISTERS: 15,
        RegistersKey.DATA_TYPE: DataTypeKey.STR,
        RegistersKey.UNIT: "",
        RegistersKey.DESCRIPTION: "Serial number",
        RegistersKey.SCALE_FACTOR: 1,
        RegistersKey.ENDIANNESS: EndiannessKey.BIG,
    },
    ProfileKey.ALWAYS_INCLUDE: [],
    ProfileKey.REGISTERS_VERBOSE: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33029,   # PV total energy (U32 spans 2)
            RegistersKey.NUM_OF_REGISTERS: 2,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33049,   # MPPT1/2 V/I + Total DC power (U32 spans 2)
            RegistersKey.NUM_OF_REGISTERS: 10,    # 33049..33058
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33093,   # Inverter temp, grid freq, lead-acid batt temp
            RegistersKey.NUM_OF_REGISTERS: 4,     # 33093..33096
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33133,   # Battery V/I/SOC + power + charge/discharge energy
            RegistersKey.NUM_OF_REGISTERS: 34,    # 33133..33166 (includes some unused registers)
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33251,   # Meter L1/L2/L3 V/I + per-phase active power
            RegistersKey.NUM_OF_REGISTERS: 12,    # 33251..33262 (includes power A/B/C which are I32 each)
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33282,   # Meter grid frequency + energy from/to grid
            RegistersKey.NUM_OF_REGISTERS: 5,     # 33282..33286
        }

    ],
    ProfileKey.REGISTERS: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33094,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Grid frequency",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33057,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "DC Power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
    ],
    ProfileKey.KEYWORDS: ["solis", "Espressif"],
}
