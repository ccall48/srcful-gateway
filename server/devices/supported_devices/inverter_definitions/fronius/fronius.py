from ....profile_keys import (
    ProtocolKey,
    ProfileKey,
    RegistersKey,
    FunctionCodeKey,
    DataTypeKey,
    EndiannessKey,
)
from ...profile import ModbusProfile
from .definitions import fronius_complete_profile
from ....common.types import ModbusDevice
from ...data_models import DERData, PVData, BatteryData, MeterData
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


MANUFACTURER = "Fronius"


class FroniusProfile(ModbusProfile):
    def __init__(self):
        super().__init__(fronius_profile)

    def profile_is_valid(self, device: ModbusDevice) -> bool:
        return True
    
    def harvest_to_ders(self, payload: dict) -> DERData:
        """Decode raw register values into three sections: PV, Battery, Meter"""
        if not payload:
            return DERData()

        decode = self.create_decoder(payload, fronius_complete_profile[ProfileKey.REGISTERS])

        # Helper function to safely convert values to float
        def safe_float(value) -> float | None:
            if value is None:
                return None
            try:
                return float(value)
            except (ValueError, TypeError):
                return None

        # Initialize data structures
        pv = PVData()
        pv.make = MANUFACTURER
        
        battery = BatteryData()
        battery.make = MANUFACTURER
        
        meter = MeterData()
        meter.make = MANUFACTURER

        # === PV SECTION ===
                # Rated power with scale factor
        rated_power = safe_float(decode(40134))  # WRtg - Maximum rated power in watts
        rated_power_sf = safe_float(decode(40135))  # WRtg_SF - Scale factor for maximum rated power
        if rated_power is not None and rated_power_sf is not None:
            pv.rated_power_W = rated_power * (10 ** rated_power_sf)

        # DC Power (PV generation, always negative for generation)
        val = safe_float(decode(40107))  # DCW - DC Power value (Total power of all DC inputs)
        if val is not None:
            pv.W = val * -1  # Negative for generation

        # MPPT1 data (String 1 from Multiple MPPT model)
        mppt1_voltage = safe_float(decode(40283))  # 1_DCV - DC Voltage String 1
        mppt1_voltage_sf = safe_float(decode(40266))  # DCV_SF - Voltage Scale Factor
        mppt1_current = safe_float(decode(40282))  # 1_DCA - DC Current String 1
        mppt1_current_sf = safe_float(decode(40265))  # DCA_SF - Current Scale Factor
        if mppt1_voltage is not None and mppt1_voltage_sf is not None:
            pv.mppt1_V = mppt1_voltage * (10 ** mppt1_voltage_sf)
        if mppt1_current is not None and mppt1_current_sf is not None:
            pv.mppt1_A = mppt1_current * (10 ** mppt1_current_sf)

        # MPPT2 data (String 2 from Multiple MPPT model)
        mppt2_voltage = safe_float(decode(40303))  # 2_DCV - DC Voltage String 2
        mppt2_voltage_sf = safe_float(decode(40266))  # DCV_SF - Voltage Scale Factor (same as MPPT1)
        mppt2_current = safe_float(decode(40302))  # 2_DCA - DC Current String 2
        mppt2_current_sf = safe_float(decode(40265))  # DCA_SF - Current Scale Factor (same as MPPT1)
        if mppt2_voltage is not None and mppt2_voltage_sf is not None:
            pv.mppt2_V = mppt2_voltage * (10 ** mppt2_voltage_sf)
        if mppt2_current is not None and mppt2_current_sf is not None:
            pv.mppt2_A = mppt2_current * (10 ** mppt2_current_sf)

        # Heat sink temperature
        # val = safe_float(decode(40111))  # TmpSnk - Coolant or Heat Sink Temperature (Not supported)
        # if val is not None:
        #     pv.heatsink_C = val

        # Total generation energy
        val = safe_float(decode(40101))  # WH - AC Lifetime Energy production
        if val is not None:
            pv.total_generation_Wh = int(val)

        # === BATTERY SECTION ===
        # Battery charge/discharge rates (from storage controls model)
        charge_rate = safe_float(decode(40326))  # InWRte - Percent of max charging rate
        discharge_rate = safe_float(decode(40325))  # OutWRte - Percent of max discharge rate
        charge_discharge_sf = safe_float(decode(40338))  # Scale factor for charge/discharge rates
        max_charge_power = safe_float(decode(40315))  # WchaMax - Setpoint for maximum charge
        max_charge_power_sf = safe_float(decode(40331))  # Scale factor for max charge power
        
        # Apply scale factors and calculate battery power
        if charge_rate is not None and max_charge_power is not None and charge_discharge_sf is not None and max_charge_power_sf is not None:
            scaled_charge_rate = charge_rate * (10 ** charge_discharge_sf)
            scaled_max_power = max_charge_power * (10 ** max_charge_power_sf)
            battery.W = (scaled_charge_rate / 100.0) * scaled_max_power  # Positive for charging
        elif discharge_rate is not None and max_charge_power is not None and charge_discharge_sf is not None and max_charge_power_sf is not None:
            scaled_discharge_rate = discharge_rate * (10 ** charge_discharge_sf)
            scaled_max_power = max_charge_power * (10 ** max_charge_power_sf)
            battery.W = -(scaled_discharge_rate / 100.0) * scaled_max_power  # Negative for discharging

        # Battery State of Charge (already as percentage, convert to fraction)
        soc_percent = safe_float(decode(40321))  # ChaState - Currently available energy as percent
        soc_sf = safe_float(decode(40335))  # Scale factor for state of charge
        if soc_percent is not None and soc_sf is not None:
            scaled_soc = soc_percent * (10 ** soc_sf)
            battery.SoC_nom_fract = scaled_soc / 100.0  # Convert % to fraction

        # Battery voltage
        battery_voltage = safe_float(decode(40323))  # InBatV - Internal battery voltage
        battery_voltage_sf = safe_float(decode(40337))  # Scale factor for battery voltage
        if battery_voltage is not None and battery_voltage_sf is not None:
            battery.V = battery_voltage * (10 ** battery_voltage_sf)

        # === METER SECTION ===
        # Grid frequency
        val = safe_float(decode(40093))  # Hz - AC Frequency value
        if val is not None:
            meter.Hz = val

        # Total AC active power (grid connection)
        val = safe_float(decode(40091))  # W - AC Power value
        if val is not None:
            meter.W = val  # Positive for import, negative for export

        # Phase voltages (line-to-neutral)
        l1_voltage = safe_float(decode(40085))  # PhVphA - AC Voltage Phase-A-to-neutral
        l2_voltage = safe_float(decode(40087))  # PhVphB - AC Voltage Phase-B-to-neutral  
        l3_voltage = safe_float(decode(40089))  # PhVphC - AC Voltage Phase-C-to-neutral
        if l1_voltage is not None:
            meter.L1_V = l1_voltage
        if l2_voltage is not None:
            meter.L2_V = l2_voltage
        if l3_voltage is not None:
            meter.L3_V = l3_voltage

        # Phase currents
        l1_current = safe_float(decode(40073))  # AphA - AC Phase-A Current value
        l2_current = safe_float(decode(40075))  # AphB - AC Phase-B Current value
        l3_current = safe_float(decode(40077))  # AphC - AC Phase-C Current value
        if l1_current is not None:
            meter.L1_A = l1_current
        if l2_current is not None:
            meter.L2_A = l2_current
        if l3_current is not None:
            meter.L3_A = l3_current

        # Phase powers (calculated from voltage and current if available)
        if l1_voltage is not None and l1_current is not None:
            meter.L1_W = l1_voltage * l1_current
        if l2_voltage is not None and l2_current is not None:
            meter.L2_W = l2_voltage * l2_current
        if l3_voltage is not None and l3_current is not None:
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


fronius_profile = {
    ProfileKey.NAME: "fronius",
    ProfileKey.MAKER: "Fronius",
    ProfileKey.VERSION: "v1",
    ProfileKey.VERBOSE_ALWAYS: True,
    ProfileKey.DISPLAY_NAME: "Fronius",
    ProfileKey.PROTOCOL: ProtocolKey.MODBUS,
    ProfileKey.DESCRIPTION: "Fronius float inverter profile",
    ProfileKey.SN: {
        RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
        RegistersKey.START_REGISTER: 40052,
        RegistersKey.NUM_OF_REGISTERS: 16,
        RegistersKey.DATA_TYPE: DataTypeKey.STR,
        RegistersKey.UNIT: "",
        RegistersKey.DESCRIPTION: "Serial number",
        RegistersKey.SCALE_FACTOR: 1,
        RegistersKey.ENDIANNESS: EndiannessKey.BIG,
    },
    ProfileKey.ALWAYS_INCLUDE: [],
    ProfileKey.REGISTERS_VERBOSE: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40073,  # Covers inverter data: currents, voltages, power, frequency, nameplate
            RegistersKey.NUM_OF_REGISTERS: 63,   # 40073 to 40135 (AphA to WRtg_SF)
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40265,  # Covers MPPT scale factors
            RegistersKey.NUM_OF_REGISTERS: 8,    # 40265 to 40272 (DCA_SF to TmsPer)
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40282,  # Covers MPPT and battery data: string currents/voltages, storage controls
            RegistersKey.NUM_OF_REGISTERS: 57,   # 40282 to 40338 (1_DCA to scale factors)
        }
    ],
    ProfileKey.REGISTERS: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40093,  # float map v1.0
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.F32,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Grid frequency",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40107,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.F32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "DC Power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
    ],
    ProfileKey.KEYWORDS: ["fronius", "u-blox ag"],
}
