from ....profile_keys import (
    ProtocolKey,
    ProfileKey,
    RegistersKey,
    FunctionCodeKey,
    DataTypeKey,
    EndiannessKey,
)
from ...profile import ModbusProfile
from ....common.types import ModbusDevice
from .definitions import sma_complete_profile
from ...data_models import DERData, PVData, BatteryData, MeterData
import logging

MANUFACTURER = "SMA"

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class SmaProfile(ModbusProfile):
    def __init__(self):
        super().__init__(sma_profile)

    def profile_is_valid(self, device: ModbusDevice) -> bool:
        return True

    def harvest_to_ders(self, payload: dict) -> DERData:
        """Decode raw register values into complete PV, Battery, and Meter data"""
        if not payload:
            return DERData()

        decode = self.create_decoder(payload, sma_complete_profile[ProfileKey.REGISTERS])

        pv = PVData()
        pv.make = MANUFACTURER
        battery = BatteryData()
        battery.make = MANUFACTURER
        meter = MeterData()
        meter.make = MANUFACTURER

        # === PV SECTION ===
        # Rated Power (register 31085 - Maximum Permanent Active Power)
        val = decode(31085)
        if val is not None and isinstance(val, (int, float)):
            pv.rated_power_W = float(val)

        # DC Power (register 30773 - DC Power Input 1)
        val = decode(30775)
        if val is not None and isinstance(val, (int, float)):
            pv.W = float(val * -1)  # Negative for generation

        # MPPT1 - DC Voltage (register 30771) and Current (register 30769)
        mppt1_voltage = decode(30771)
        mppt1_current = decode(30769)
        if mppt1_voltage is not None and isinstance(mppt1_voltage, (int, float)):
            pv.mppt1_V = float(mppt1_voltage)
        if mppt1_current is not None and isinstance(mppt1_current, (int, float)):
            pv.mppt1_A = float(mppt1_current)
            
        mppt2_voltage = decode(30959)
        mppt2_current = decode(30957)
        if mppt2_voltage is not None and isinstance(mppt2_voltage, (int, float)):
            pv.mppt2_V = float(mppt2_voltage)
        if mppt2_current is not None and isinstance(mppt2_current, (int, float)):
            pv.mppt2_A = float(mppt2_current)

        # Heat Sink Temperature (register 34109 - Heat Sink Temperature 1)
        val = decode(30953)
        if val is not None and isinstance(val, (int, float)):
            pv.heatsink_C = float(val)

        # Total generation energy (register 30513 - Total AC Energy Fed In 64bit)
        val = decode(30513)
        if val is not None and isinstance(val, (int, float)):
            pv.total_generation_Wh = int(val)

        # === BATTERY SECTION ===
        # Battery Power (calculated from voltage * current)
        battery_voltage = decode(30851)  # Battery_Voltage
        battery_current = decode(30843)  # Battery_Current
        if battery_voltage is not None and isinstance(battery_voltage, (int, float)) and \
           battery_current is not None and isinstance(battery_current, (int, float)):
            battery.V = float(battery_voltage)
            battery.A = float(battery_current)
            battery.W = float(battery_voltage * battery_current)

        # Battery State of Charge (register 30845)
        val = decode(30845)
        if val is not None and isinstance(val, (int, float)):
            battery.SoC_nom_fract = float(val / 100.0)  # Convert from percentage to fraction

        # Battery Temperature (register 30849)
        val = decode(30849)
        if val is not None and isinstance(val, (int, float)):
            battery.heatsink_C = float(val)

        # Total Discharged Energy
        total_discharge_Wh = decode(31401)
        battery.total_discharge_Wh = int(total_discharge_Wh) if total_discharge_Wh is not None else None

        # Total Charged Energy
        total_charge_Wh = decode(31397)
        battery.total_charge_Wh = int(total_charge_Wh) if total_charge_Wh is not None else None

        # === METER SECTION ===
        # Total AC Power
        val = decode(30885)
        if val is not None and isinstance(val, (int, float)):
            meter.W = float(val)

        # Grid Frequency
        val = decode(30901)
        if val is not None and isinstance(val, (int, float)):
            meter.Hz = float(val)

        # L1 
        l1_voltage = decode(30903)
        l1_current = decode(30909)
        l1_power = decode(30887)
        if l1_voltage is not None and isinstance(l1_voltage, (int, float)):
            meter.L1_V = float(l1_voltage)
        if l1_current is not None and isinstance(l1_current, (int, float)):
            meter.L1_A = float(l1_current)
        if l1_power is not None and isinstance(l1_power, (int, float)):
            meter.L1_W = float(l1_power)

        # L2
        l2_voltage = decode(30905)
        l2_current = decode(30911)
        l2_power = decode(30889)
        if l2_voltage is not None and isinstance(l2_voltage, (int, float)):
            meter.L2_V = float(l2_voltage)
        if l2_current is not None and isinstance(l2_current, (int, float)):
            meter.L2_A = float(l2_current)
        if l2_power is not None and isinstance(l2_power, (int, float)):
            meter.L2_W = float(l2_power)

        # L3
        l3_voltage = decode(30907)
        l3_current = decode(30913)
        l3_power = decode(30891)
        if l3_voltage is not None and isinstance(l3_voltage, (int, float)):
            meter.L3_V = float(l3_voltage)
        if l3_current is not None and isinstance(l3_current, (int, float)):
            meter.L3_A = float(l3_current)
        if l3_power is not None and isinstance(l3_power, (int, float)):
            meter.L3_W = float(l3_power)
            
        # Total Imported Real Energy - 32-bit (registers 30581-30582)
        total_import_Wh = decode(30581)
        meter.total_import_Wh = int(total_import_Wh) if total_import_Wh is not None else None

        # Total Exported Real Energy - 32-bit (registers 30583-30584)
        total_export_Wh = decode(30583)
        meter.total_export_Wh = int(total_export_Wh) if total_export_Wh is not None else None
        
        logger.debug(f"Decoded PV Data: {pv.to_dict()}")
        logger.debug(f"Decoded Battery Data: {battery.to_dict()}")   
        logger.debug(f"Decoded Meter Data: {meter.to_dict()}")

        # Build result with only populated sections
        result = DERData()
        if any(getattr(pv, f) is not None for f in pv.__dataclass_fields__ if f not in ['type', 'make']):
            result.pv = pv
        if any(getattr(battery, f) is not None for f in battery.__dataclass_fields__ if f not in ['type', 'make']):
            result.battery = battery
        if any(getattr(meter, f) is not None for f in meter.__dataclass_fields__ if f not in ['type', 'make']):
            result.meter = meter

        return result


sma_profile = {
    ProfileKey.NAME: "sma",
    ProfileKey.MAKER: "SMA",
    ProfileKey.VERSION: "v1",
    ProfileKey.VERBOSE_ALWAYS: True,
    ProfileKey.DISPLAY_NAME: "SMA",
    ProfileKey.PROTOCOL: ProtocolKey.MODBUS,
    ProfileKey.DESCRIPTION: "Another inverter profile...",
    ProfileKey.SN: {
        RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
        RegistersKey.START_REGISTER: 40067,
        RegistersKey.NUM_OF_REGISTERS: 2,
        RegistersKey.DATA_TYPE: DataTypeKey.U32,
        RegistersKey.UNIT: "",
        RegistersKey.DESCRIPTION: "Serial number",
        RegistersKey.SCALE_FACTOR: 1,
        RegistersKey.ENDIANNESS: EndiannessKey.BIG,
    },
    ProfileKey.ALWAYS_INCLUDE: [],
    ProfileKey.REGISTERS_VERBOSE: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30513,
            RegistersKey.NUM_OF_REGISTERS: 4,
        },  # Total_AC_Energy_Fed_In_64bit
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30581,
            RegistersKey.NUM_OF_REGISTERS: 4,
        },  # Meter_Reading_Purchased_Electricity, Meter_Reading_Grid_Feed_In
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30769,
            RegistersKey.NUM_OF_REGISTERS: 8,
        },  # DC_Current_Input_1, DC_Voltage_Input_1, Active_Power_All_Phases
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30803, # Temporary fix for frequency
            RegistersKey.NUM_OF_REGISTERS: 2,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30843,
            RegistersKey.NUM_OF_REGISTERS: 10,
        },  # Battery_Current, Battery_State_of_Charge, Battery_Temperature, Battery_Voltage
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30885,
            RegistersKey.NUM_OF_REGISTERS: 8,
        },  # External_Grid_Power, External_Grid_Power_L1, External_Grid_Power_L2, External_Grid_Power_L3
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30901,
            RegistersKey.NUM_OF_REGISTERS: 14,
        },  # External_Grid_Frequency, External_Grid_Voltage_L1-L3, External_Grid_Current_L1-L3
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30953,
            RegistersKey.NUM_OF_REGISTERS: 2,
        }, # Internal_Temperature_1
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30957,
            RegistersKey.NUM_OF_REGISTERS: 4,
        },  # DC_Current_Input_2, DC_Voltage_Input_2
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 31085,
            RegistersKey.NUM_OF_REGISTERS: 2,
        },  # Nominal_Power_OK_Mode
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 31397,
            RegistersKey.NUM_OF_REGISTERS: 8,
        },  # Battery_State_of_Charge_Wh, Battery_State_of_Discharge_Wh
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 34109,
            RegistersKey.NUM_OF_REGISTERS: 2,
        },  # Heat_Sink_Temperature_1
    ],
    ProfileKey.REGISTERS: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30803,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Grid frequency",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 30775,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "DC Power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
        },
    ],
    ProfileKey.KEYWORDS: ["sma"],
}
