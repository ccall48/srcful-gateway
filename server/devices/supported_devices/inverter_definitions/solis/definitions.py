from ....profile_keys import ProfileKey, RegistersKey, EndiannessKey, FunctionCodeKey, DataTypeKey


# Solis Inverter MODBUS Register Mappings
# Based on Solis Inverter MODBUS Protocol Documentation
# Function codes: 0x04 (READ_INPUT_REGISTERS) for inverter data
# All addresses are decimal as provided in documentation

solis_complete_profile = {
    ProfileKey.REGISTERS: [
        # =============================================================================
        # INVERTER MODEL INFORMATION (Register 35000)
        # Function Code: 0x04 (READ_INPUT_REGISTERS)
        # =============================================================================
        {
            RegistersKey.NAME: "Inverter_Model_Definition",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 35000,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Solis Inverter Model Definition. 0000=no definition, 1010=1phase grid-tied inverter (0.7-8K1P/7-10K1P), 1020=3phase grid-tied inverter (3-20K 3P), 1021=3phase grid-tied inverter (25-50K/50-70K/80-110K/90-136K/125K/250K), 2030=1phase LV Hybrid, 2031=1phase LV AC Couple, 2032=5-15kWh all in one hybrid, 2040=1phase HV Hybrid, 2050=3phases LV Hybrid, 2060=3phases HV Hybrid 5G, 2070=3phases HV Hybrid S6, 2080=1phase HV Hybrid S6, 2090=1phase LV Hybrid S6, 1070=External EPM device, 3010=OGI Off-grid inverter",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # DEVICE INFORMATION (Registers 33000-33030)
        # Function Code: 0x04 (READ_INPUT_REGISTERS)
        # =============================================================================
        {
            RegistersKey.NAME: "Model_Number",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33000,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Inverter Model Number",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DSP_Version",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33001,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "DSP Software Version (Hex)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "HMI_Version",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33002,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "HMI Software Version (Hex)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Protocol_Version",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33003,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Protocol Version (Hex)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Serial_Number",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33004,
            RegistersKey.NUM_OF_REGISTERS: 16,
            RegistersKey.DATA_TYPE: DataTypeKey.STR,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "32 bit ASCII Serial Number. Ginlong takes high 15 bits as effective SN number. Display format: 33004='01', 33005='23' corresponds to '0123'",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Initial_Startup_Setting_Flag",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,  
            RegistersKey.START_REGISTER: 33020,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Initial Startup Setting Flag. 1=Initial startup setting completed, 0=Haven't done initial startup setting",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Year",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33024,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "years",
            RegistersKey.DESCRIPTION: "Initial Startup Year (0-99 years)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Month",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33025,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "months",
            RegistersKey.DESCRIPTION: "Initial Startup Month",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Day",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33026,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "days",
            RegistersKey.DESCRIPTION: "Initial Startup Day",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Hour",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33027,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "hours",
            RegistersKey.DESCRIPTION: "Initial Startup Hour",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Minute",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33028,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "minutes",
            RegistersKey.DESCRIPTION: "Initial Startup Minute",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Startup_Second",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33029,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "seconds",
            RegistersKey.DESCRIPTION: "Initial Startup Second",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # INPUT/OUTPUT CONFIGURATION (Registers 33033-33040)
        # =============================================================================
        {
            RegistersKey.NAME: "AC_Output_Type",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33033,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "AC Output Type. 0=Single Phase, 1=Three phase four wires, 2=Three phase three wires, 3=Three phase four wires OR Three phase three wires",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Input_Type",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33034,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "DC Input Type. 0=1 input, 1=2 inputs, 2=3 inputs, 3=4 inputs",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # DC INPUT MEASUREMENTS (Registers 33049-33058)
        # =============================================================================
        {
            RegistersKey.NAME: "DC_Voltage_1",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33049,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Voltage Input 1 (0.1V scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Current_1",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33050,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "DC Current Input 1 (0.1A scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Voltage_2",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33051,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Voltage Input 2 (0.1V scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Current_2",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33052,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "DC Current Input 2 (0.1A scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Voltage_3",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33053,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Voltage Input 3 (0.1V scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Current_3",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33054,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "DC Current Input 3 (0.1A scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Voltage_4",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33055,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Voltage Input 4 (0.1V scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Current_4",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33056,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "DC Current Input 4 (0.1A scale)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Total_DC_Output_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33057,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Total DC Output Power (PV Power)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # ENERGY GENERATION DATA (Registers 33029-33046)
        # =============================================================================
        {
            RegistersKey.NAME: "PV_Total_Energy_Generation",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33029,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "PV Total Energy Generation",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # SYSTEM STATUS AND VERSIONS (Registers 33069-33072) 
        # =============================================================================
        {
            RegistersKey.NAME: "HMI_Sub_Version",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33069,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "HMI Sub Version (For test department only)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Alarm_Code_Data",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33070,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Alarm Code Data (For internal use)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Bus_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33071,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Bus Voltage",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "DC_Bus_Half_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33072,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "DC Bus Half Voltage",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # AC VOLTAGE AND CURRENT MEASUREMENTS (Registers 33073-33078)
        # =============================================================================
        {
            RegistersKey.NAME: "AB_Line_Voltage_A_Phase_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33073,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "AB Line Voltage / A Phase Voltage",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "BC_Line_Voltage_B_Phase_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33074,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "BC Line Voltage / B Phase Voltage",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "CA_Line_Voltage_C_Phase_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33075,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "CA Line Voltage / C Phase Voltage",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "A_Phase_Current",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33076,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "A Phase Current",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "B_Phase_Current",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33077,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "B Phase Current",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "C_Phase_Current",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33078,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "C Phase Current",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # POWER MEASUREMENTS (Registers 33079-33084)
        # =============================================================================
        {
            RegistersKey.NAME: "Active_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33079,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Active Power (Note: 1PH RHI xx version and before is PV power and changed to inverting power as the 33157)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Reactive_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33081,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Reactive Power (Inverting reactive power)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Apparent_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33083,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "VA",
            RegistersKey.DESCRIPTION: "Apparent Power (Inverting apparent power)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # WORKING MODES AND GRID STANDARDS (Registers 33091-33092)
        # =============================================================================
        {
            RegistersKey.NAME: "Standard_Working_Modes",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33091,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Working modes: 00=No response mode, 01=Volt-watt default, 02=Volt-var, 03=Fixed power factor, 04=Fix reactive power, 05=Power-PF, 06=Rule21Volt-watt",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Grid_Standards",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33092,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Grid Standards (See Appendix 3)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # TEMPERATURE AND STATUS (Registers 33093-33099)
        # =============================================================================
        {
            RegistersKey.NAME: "Inverter_Module_Temperature",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33093,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "°C",
            RegistersKey.DESCRIPTION: "Inverter Module Temperature (AC NTC IGBT)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Grid_Frequency",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33094,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Grid Frequency",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverter_Current_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33095,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Inverter Current Status (See Appendix 2)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Lead_Acid_Battery_Temperature",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33096,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "°C",
            RegistersKey.DESCRIPTION: "Lead-acid Battery Temperature",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Function_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33097,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Function Status. BIT00: DRM function (0=OFF, 1=ON), BIT01-15: Reserved",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Current_DRM_Code_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33098,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Current DRM Code Status",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverter_Cabinet_Temperature",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33099,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "°C",
            RegistersKey.DESCRIPTION: "Inverter Cabinet Temperature",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # POWER CONTROL SETTINGS (Registers 33100-33113)
        # =============================================================================
        {
            RegistersKey.NAME: "Limit_Active_Power_Adjustment",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33100,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Limit Active Power Adjustment Rated Power. For off-grid inverter: 10000=100%, Setting range (0-100%), 100%=Rated power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Limit_Reactive_Power_Adjustment",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33102,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Limit Reactive Power Adjustment Rated Power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Limited_Power_Actual_Value",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33104,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "%",
            RegistersKey.DESCRIPTION: "Limited Power Actual Value",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PF_Adjustment_Actual_Value",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33105,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "PF Adjustment Actual Value. PF Low: (800=0.80, 1000=1.00), (-800=-0.80, -1000=-1.00), (PF 1.00 & -1.00 are the same), Setting range (-0.80 to 0.80)",
            RegistersKey.SCALE_FACTOR: 0.001,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Limited_Reactive_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33106,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "%",
            RegistersKey.DESCRIPTION: "Limited Reactive Power. 15KW and below have no such function. Setting range (-6000 to +6000), Default: 0. This function is only for Working mode 4",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverter_Module_Temperature_2",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33107,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "°C",
            RegistersKey.DESCRIPTION: "Inverter Module Temperature 2 (For off grid temperature, same function as 33093, NTC different position)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Batch_Upgrade_Support",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33113,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Batch Upgrade Support. Bit0: 0=DSP doesn't support, 1=DSP support; Bit4: 0=ARM doesn't support, 1=ARM support",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # OPERATION STATUS AND MODES (Registers 33114-33125)
        # =============================================================================
        {
            RegistersKey.NAME: "FCAS_Mode_Running_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33114,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "FCAS Mode Running Status. 0=not running, 1=running, Default: 0",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Setting_Flag_Bit",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33115,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Setting Flag Bit (See Appendix 8)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_01",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33116,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 01 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_02",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33117,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 02 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_03",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33118,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 03 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_04",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33119,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 04 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_05",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33120,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 05 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Operating_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33121,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Operating Status (See Appendix 6)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Operating_Mode",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33122,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Operating Mode. BIT00: UPS Mode (Inverter off grid and running without alarm) 0=Stop, 1=Run; BIT01-BIT15: Reserved",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Working_Mode_Running_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33123,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Working Mode Running Status. Every Bit represents one working mode running status. 0=Stop, 1=Run. BIT00: Volt-watt, BIT01: Volt-var, BIT02: Fixed power factor, BIT03: Fix reactive power, BIT04: Power-PF, BIT05-BIT15: Reserved. Note: BIT01-04 reactive power related mode can only run 1 mode at a time",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Fault_Code_06",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33124,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Fault Code 06 (See Appendix 5)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # METER DATA (Registers 33126-33132)
        # =============================================================================
        {
            RegistersKey.NAME: "Meter_Total_Active_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33126,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "Wh",
            RegistersKey.DESCRIPTION: "Meter Total Active Energy (1=1Wh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33128,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Meter Voltage (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Current",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33129,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Meter Current (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Active_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33130,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Meter Active Power (1=1W). Positive: to grid, Negative: from grid",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Storage_Control_Switching_Value",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33132,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Storage Control Switching Value (See Appendix 7)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # BATTERY DATA (Registers 33133-33146)
        # =============================================================================
        {
            RegistersKey.NAME: "Battery_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33133,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Battery Voltage (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Current",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33134,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Battery Current (10=1A). Positive: charge, Negative: discharge. Note: Not support negative value. Direction is determined by 33135",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Current_Direction",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33135,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Battery Current Direction. 0=charge, 1=discharge",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "LLC_Bus_Voltage",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33136,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "LLC Bus Voltage (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Voltage_Phase_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33137,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Backup AC Voltage Phase A (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Current_Phase_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33138,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Backup AC Current Phase A (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Capacity_SOC",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33139,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "%",
            RegistersKey.DESCRIPTION: "Battery Capacity SOC (100=100%)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Health_SOH",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33140,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "%",
            RegistersKey.DESCRIPTION: "Battery Health SOH (100=100%)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Voltage_From_BMS",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33141,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Battery Voltage from BMS (100=1V)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Current_From_BMS",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33142,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Battery Current from BMS (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Charge_Current_Limitation",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33143,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Battery Charge Current Limitation from BMS (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Discharge_Current_Limitation",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33144,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Battery Discharge Current Limitation from BMS (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Fault_Status_01",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33145,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Battery Fault Status 01 from BMS. Various fault bits for 3-5K LV Hybrid and 5-10K HV Hybrid models",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Fault_Status_02",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33146,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Battery Fault Status 02 from BMS. Various fault bits for 3-5K LV Hybrid and 5-10K HV Hybrid models",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # LOAD POWER DATA (Registers 33147-33157)
        # =============================================================================
        {
            RegistersKey.NAME: "Household_Load_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33147,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Household Load Power (1=1W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_Load_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33148,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Backup Load Power (1=1W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33149,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Battery Power (1=1W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverting_Power_Inverter_AC_Grid_Port_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33151,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Inverting Power / Inverter AC Grid Port Power (1=1W). Positive: to grid, Negative: from grid. Note: Include backup load power. Inverter AC grid port active power",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Voltage_Phase_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33153,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Backup AC Voltage Phase B (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Current_Phase_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33154,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Backup AC Current Phase B (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Voltage_Phase_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33155,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Backup AC Voltage Phase C (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Backup_AC_Current_Phase_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33156,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Backup AC Current Phase C (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverting_Power_Rectifying_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33157,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Inverting Power/Rectifying Power (1=10W). Note: DSP calculated inverting power, PV active + BAT active",
            RegistersKey.SCALE_FACTOR: 10,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # BATTERY MODEL INFORMATION (Registers 33158-33160)
        # =============================================================================
        {
            RegistersKey.NAME: "DSP_Read_Battery_Model",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33158,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "DSP Read Battery Model. LV: 0x0000=no battery, 0x0001=PYLON_LV, 0x0002=User define, 0x0003=B_BOX_LV BYD. HV: 0x0000=no battery, 0x0100=PYLON_HV, 0x0200=User define, 0x0300=B_BOX_HV BYD, 0x0400=LG_HV LG, 0x0500=SOLUNA_HV",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Detected",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33159,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Battery Detected. Only for 1P HV hybrid (Not for APP, only for internal test). 1=Detected, 0=Not detected",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Current_Battery_Model",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33160,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Current Battery Model. LV hybrid: 0x0000=no battery model, 0x0001=PYLON_LV, 0x0002=User define, 0x0003=B_BOX_LV BYD. HV hybrid: 0x0000=no battery model, 0x0100=PYLON_HV, 0x0200=User define, 0x0300=B_BOX_HV BYD, 0x0400=LG_HV LG, 0x0500=SOLUNA_HV",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # BATTERY ENERGY DATA (Registers 33161-33190)
        # =============================================================================
        {
            RegistersKey.NAME: "Battery_Total_Charge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33161,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Battery Total Charge Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Today_Battery_Charge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33163,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Today Battery Charge Energy (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Yesterday_Battery_Charge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33164,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Yesterday Battery Charge Energy (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Battery_Total_Discharge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33165,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Battery Total Discharge Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Today_Battery_Discharge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33167,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Today Battery Discharge Energy (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Yesterday_Battery_Discharge_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33168,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Yesterday Battery Discharge Energy (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Total_Energy_Imported_From_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33169,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Total Energy Imported from Grid (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Today_Energy_Imported_From_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33171,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Today Energy Imported from Grid (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Yesterday_Energy_Imported_From_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33172,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Yesterday Energy Imported from Grid (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Total_Energy_Fed_Into_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33173,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Total Energy Fed into Grid (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Today_Energy_Fed_Into_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33175,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Today Energy Fed into Grid (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Yesterday_Energy_Fed_Into_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33176,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Yesterday Energy Fed into Grid (10=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Total_Load_Energy_Consumption",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33177,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Total Load Energy Consumption (1=1kWh). Note: House Load + Backup load",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Today_Load_Energy_Consumption",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33179,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Today Load Energy Consumption (10=1kWh). Note: House Load + Backup load",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Yesterday_Energy_Consumption",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33180,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Yesterday Energy Consumption (10=1kWh). Note: House Load + Backup load",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Clear_Energy_Record_Status",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33181,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "%",
            RegistersKey.DESCRIPTION: "Clear Energy Record Status (1=1%). Range: 0-100%, Default: 0%",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverting_Export_Total_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33182,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Inverting Export Total Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Grid_Charge_Battery_Total_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33184,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Grid Charge Battery Total Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverter_AC_Grid_Port_Export_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33186,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Inverter AC Grid Port Export Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Inverter_AC_Grid_Port_Import_Energy",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33188,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Inverter AC Grid Port Import Energy (1=1kWh)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # DETAILED METER DATA (Registers 33251-33275)
        # Function Code: 0x04 (READ_INPUT_REGISTERS)
        # =============================================================================
        {
            RegistersKey.NAME: "Meter_AC_Voltage_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33251,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Meter AC Voltage Phase A (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_AC_Current_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33252,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Meter AC Current Phase A (100=1A)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_AC_Voltage_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33253,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Meter AC Voltage Phase B (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_AC_Current_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33254,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Meter AC Current Phase B (100=1A)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_AC_Voltage_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33255,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "Meter AC Voltage Phase C (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_AC_Current_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33256,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "Meter AC Current Phase C (100=1A)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Active_Power_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33257,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Meter Active Power Phase A (1000=1kW, result in W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Active_Power_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33259,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Meter Active Power Phase B (1000=1kW, result in W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Active_Power_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33261,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Meter Active Power Phase C (1000=1kW, result in W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Total_Active_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33263,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "W",
            RegistersKey.DESCRIPTION: "Meter Total Active Power (1000=1kW, result in W)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Reactive_Power_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33265,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Meter Reactive Power Phase A (1=1Var)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Reactive_Power_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33267,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Meter Reactive Power Phase B (1=1Var)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Reactive_Power_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33269,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Meter Reactive Power Phase C (1=1Var)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Total_Reactive_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33271,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "Var",
            RegistersKey.DESCRIPTION: "Meter Total Reactive Power (1=1Var)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Apparent_Power_A",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33273,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "VA",
            RegistersKey.DESCRIPTION: "Meter Apparent Power Phase A (1=1VA)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Apparent_Power_B",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33275,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "VA",
            RegistersKey.DESCRIPTION: "Meter Apparent Power Phase B (1=1VA)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Apparent_Power_C",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33277,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "VA",
            RegistersKey.DESCRIPTION: "Meter Apparent Power Phase C (1=1VA)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Total_Apparent_Power",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33279,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.I32,
            RegistersKey.UNIT: "VA",
            RegistersKey.DESCRIPTION: "Meter Total Apparent Power (1=1VA)",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Power_Factor",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33281,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "",
            RegistersKey.DESCRIPTION: "Meter Power Factor (100=1.0). Range: -1.0 to -0.8 and +0.8 to +1.0",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Grid_Frequency",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33282,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "Hz",
            RegistersKey.DESCRIPTION: "Meter Grid Frequency (100=1Hz)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Total_Active_Energy_From_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33283,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Meter Total Active Energy From Grid (100=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Meter_Total_Active_Energy_To_Grid",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33285,
            RegistersKey.NUM_OF_REGISTERS: 2,
            RegistersKey.DATA_TYPE: DataTypeKey.U32,
            RegistersKey.UNIT: "kWh",
            RegistersKey.DESCRIPTION: "Meter Total Active Energy To Grid (100=1kWh)",
            RegistersKey.SCALE_FACTOR: 0.01,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },

        # =============================================================================
        # PV CURVE DATA (Registers 33341-33352)
        # =============================================================================
        {
            RegistersKey.NAME: "IV_Curve_Number",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33341,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "IV Curve Number. 0=No IV curve, 1=1 IV curve, 2=2 IV curves, etc. Max 30",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "Current_IV_Curve_Number",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33342,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "N/A",
            RegistersKey.DESCRIPTION: "Current IV Curve Number. 1=No IV curve, 1=1 IV curve, 2=2 IV curves, etc. Max 30",
            RegistersKey.SCALE_FACTOR: 1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_V_1",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33343,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "PV Voltage 1 (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_I_1",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33344,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "PV Current 1 (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_V_2",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33345,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "PV Voltage 2 (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_I_2",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33346,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "PV Current 2 (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_V_3",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33347,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "PV Voltage 3 (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_I_3",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33348,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "PV Current 3 (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_V_4",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33349,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "PV Voltage 4 (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_I_4",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33350,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "PV Current 4 (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_V_5",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33351,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.U16,
            RegistersKey.UNIT: "V",
            RegistersKey.DESCRIPTION: "PV Voltage 5 (10=1V)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        },
        {
            RegistersKey.NAME: "PV_I_5",
            RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_INPUT_REGISTERS,
            RegistersKey.START_REGISTER: 33352,
            RegistersKey.NUM_OF_REGISTERS: 1,
            RegistersKey.DATA_TYPE: DataTypeKey.I16,
            RegistersKey.UNIT: "A",
            RegistersKey.DESCRIPTION: "PV Current 5 (10=1A)",
            RegistersKey.SCALE_FACTOR: 0.1,
            RegistersKey.ENDIANNESS: EndiannessKey.BIG
        }
    ]
}