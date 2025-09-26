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
from .definitions import solaredge_complete_profile
from ...data_models import DERData, PVData, BatteryData, MeterData
import logging
import re

# Constants
MANUFACTURER = "SolarEdge"

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def apply_scale_factor(val, sf):
    """Apply scale factor using formula: val * (10**sf)"""
    
    if sf and sf > 1000: 
        sf = 0 # Prevent absurd scale factors (SunSpec) in the MPPT registers for example (40123-40125)
    logger.debug(f"Applying scale factor: val={val}, sf={sf}")
    if isinstance(val, (int, float)) and isinstance(sf, (int, float)):
        return val * (10**sf)
    return None

def parse_rated_power(model_str):
    """Parse rated power from SolarEdge model string and return power in Watts.
    
    Examples:
        SE5K-RWS48BEN4 -> 5000
        SE3000H-RW000BEN4 -> 3000
        SE3680H-RW000BEN4 -> 3680
    """
    
    if not model_str:
        return None
    
    # Pattern 1: nK format (SE5K-...) 
    k_match = re.search(r'SE(\d+)K', model_str)
    if k_match:
        return int(k_match.group(1)) * 1000
    
    # Pattern 2: SEnnnH format (SE3000H-...)
    h_match = re.search(r'SE(\d+)H', model_str)
    if h_match:
        return int(h_match.group(1))
    
    return None

class SolarEdgeProfile(ModbusProfile):
    def __init__(self):
        super().__init__(solaredge_profile)

    def profile_is_valid(self, device: ModbusDevice) -> bool:
        return True

    def harvest_to_ders(self, payload: dict) -> DERData:
        """Decode raw register values into three sections: PV, Battery, Meter"""
        if not payload:
            return DERData()

        try:
            decode = self.create_decoder(payload, solaredge_complete_profile[ProfileKey.REGISTERS])
        except Exception as e:
            logger.error(f"Error creating decoder: {e}")
            return DERData()

        pv = PVData()
        pv.make = MANUFACTURER
        battery = BatteryData()
        battery.make = MANUFACTURER
        meter = MeterData()
        meter.make = MANUFACTURER

        # === PV SECTION ===
        # Apply scale factors using separate registers: val * (10**sf)
        # Based on SolarEdge SunSpec documentation
        scaled_val = apply_scale_factor(decode(40083), decode(40084))
        pv.W = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Parse rated power from model string (register 40020 contains C_Model)
        model_str = decode(40020)
        rated_power = parse_rated_power(model_str)
        pv.rated_power_W = rated_power
        
        # MPPT1 - DC Voltage (register 40141, SF at 40124 - DCV_SF)
        scaled_val = apply_scale_factor(decode(40141), decode(40124))
        pv.mppt1_V = float(scaled_val) if scaled_val is not None else None
        
        # MPPT1 - DC Current (register 40140, SF at 40123 - DCA_SF) 
        scaled_val = apply_scale_factor(decode(40140), decode(40123))
        pv.mppt1_A = float(scaled_val) if scaled_val is not None else None
        
        # MPPT2 - DC Voltage (register 40161, SF at 40124 - DCV_SF)
        scaled_val = apply_scale_factor(decode(40161), decode(40124))
        pv.mppt2_V = float(scaled_val) if scaled_val is not None else None
        
        # MPPT2 - DC Current (register 40160, SF at 40123 - DCA_SF)
        scaled_val = apply_scale_factor(decode(40160), decode(40123))
        pv.mppt2_A = float(scaled_val) if scaled_val is not None else None
        
        # Heatsink Temperature (register 40103, SF at 40106)
        scaled_val = apply_scale_factor(decode(40103), decode(40106))
        pv.heatsink_C = float(scaled_val) if scaled_val is not None else None
        
        # Total generation - 32-bit accumulator (registers 40093-40094, SF at 40095)
        scaled_val = apply_scale_factor(decode(40093), decode(40095))
        pv.total_generation_Wh = int(scaled_val) if scaled_val is not None else None

        # === BATTERY SECTION ===
        # Note: SolarEdge registers for battery not available in current mapping

        # === METER SECTION ===
        # Apply scale factors using separate registers: val * (10**sf)
        # Based on SolarEdge SunSpec Meter Model documentation
        
        # Total Real Power (register 40100, SF at 40101)
        scaled_val = apply_scale_factor(decode(40100), decode(40101))
        meter.W = float(scaled_val) * -1 if scaled_val is not None else None
        
        # AC Frequency (register 40085, SF at 40086)
        scaled_val = apply_scale_factor(decode(40085), decode(40086))
        meter.Hz = float(scaled_val) if scaled_val is not None else None
        
        # Phase A to Neutral Voltage (register 40196, SF at 40203)
        scaled_val = apply_scale_factor(decode(40196), decode(40203))
        meter.L1_V = float(scaled_val) if scaled_val is not None else None
        
        # Phase A Current (register 40191, SF at 40194)
        scaled_val = apply_scale_factor(decode(40191), decode(40194))
        meter.L1_A = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Phase A Real Power (register 40207, SF at 40210)
        scaled_val = apply_scale_factor(decode(40207), decode(40210))
        meter.L1_W = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Phase B to Neutral Voltage (register 40197, SF at 40203)
        scaled_val = apply_scale_factor(decode(40197), decode(40203))
        meter.L2_V = float(scaled_val) if scaled_val is not None else None
        
        # Phase B Current (register 40192, SF at 40194)
        scaled_val = apply_scale_factor(decode(40192), decode(40194))
        meter.L2_A = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Phase B Real Power (register 40208, SF at 40210)
        scaled_val = apply_scale_factor(decode(40208), decode(40210))
        meter.L2_W = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Phase C to Neutral Voltage (register 40198, SF at 40203)
        scaled_val = apply_scale_factor(decode(40198), decode(40203))
        meter.L3_V = float(scaled_val) if scaled_val is not None else None
        
        # Phase C Current (register 40193, SF at 40194)
        scaled_val = apply_scale_factor(decode(40193), decode(40194))
        meter.L3_A = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Phase C Real Power (register 40209, SF at 40210)
        scaled_val = apply_scale_factor(decode(40209), decode(40210))
        meter.L3_W = float(scaled_val) * -1 if scaled_val is not None else None
        
        # Total Imported Real Energy - 32-bit (registers 40234-40235, SF at 40242)
        scaled_val = apply_scale_factor(decode(40234), decode(40242))
        meter.total_import_Wh = int(scaled_val) if scaled_val is not None else None
        
        # Total Exported Real Energy - 32-bit (registers 40226-40227, SF at 40242)
        scaled_val = apply_scale_factor(decode(40226), decode(40242))
        meter.total_export_Wh = int(scaled_val) if scaled_val is not None else None


        # Build result with only populated sections
        try:
            result = DERData()
            if any(getattr(pv, f) is not None for f in pv.__dataclass_fields__ if f not in ['type', 'make']):
                result.pv = pv
            if any(getattr(battery, f) is not None for f in battery.__dataclass_fields__ if f not in ['type', 'make']):
                result.battery = battery
            if any(getattr(meter, f) is not None for f in meter.__dataclass_fields__ if f not in ['type', 'make']):
                result.meter = meter

            logger.info("SolarEdge harvest_to_ders completed successfully")
            return result
        except Exception as e:
            logger.error(f"Error building result: {e}")
            return DERData()


solaredge_profile = {
    ProfileKey.NAME: "solaredge",
    ProfileKey.MAKER: "SolarEdge",
    ProfileKey.VERSION: "v1",
    ProfileKey.VERBOSE_ALWAYS: True,
    ProfileKey.DISPLAY_NAME: "SolarEdge",
    ProfileKey.PROTOCOL: ProtocolKey.MODBUS,
    ProfileKey.DESCRIPTION: "SolarEdge inverter profile",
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
            RegistersKey.START_REGISTER: 40000,
            RegistersKey.NUM_OF_REGISTERS: 69,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40069,
            RegistersKey.NUM_OF_REGISTERS: 33,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40106,
            RegistersKey.NUM_OF_REGISTERS: 3,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40121,
            RegistersKey.NUM_OF_REGISTERS: 70,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40191,
            RegistersKey.NUM_OF_REGISTERS: 125,
        },
    ],
    ProfileKey.REGISTERS: [
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40085,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Grid frequency",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
            RegistersKey.SCALE_FACTOR_REGISTER: 40086,
        },
        {
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
            RegistersKey.START_REGISTER: 40100,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "DC Power",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG,
            RegistersKey.SCALE_FACTOR_REGISTER: 40101,
        },
    ],
    ProfileKey.KEYWORDS: ["solaredge"],
}
