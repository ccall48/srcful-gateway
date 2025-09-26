# MODBUS Register Definition Creation Prompt

## Overview

This prompt guides the systematic creation of comprehensive MODBUS register definition files for inverter/device profiles, following established patterns and ensuring robust, error-free implementations.

## Prerequisites

- Review `profile_keys.py` for available data types and enum values
- Understand the target device's MODBUS register mapping documentation
- Have access to the device's technical specification with register addresses, data types, and scale factors

## Core Rules & Requirements

### 1. File Structure & Imports

```python
from ....profile_keys import ProfileKey, RegistersKey, EndiannessKey, FunctionCodeKey, DataTypeKey

# [Device] Complete [Protocol] MODBUS Register Mappings
# Based on [Device] - [Protocol] - Technical Note Version X.X, [Date]
# This file contains all [list major register blocks]

[device]_complete_profile = {
    ProfileKey.REGISTERS: [
        # Register definitions go here
    ]
}
```

### 2. Data Type Rules (CRITICAL)

**Available Data Types** (from profile_keys.py):

- `DataTypeKey.U16` - Unsigned 16-bit integer
- `DataTypeKey.I16` - Signed 16-bit integer
- `DataTypeKey.U32` - Unsigned 32-bit integer (spans 2 registers)
- `DataTypeKey.STR` - String data

**NEVER use**:

- `S16` (does not exist)
- `INT16` (does not exist)
- Any data type not defined in `DataTypeKey`

### 3. Scale Factor Rules (CRITICAL)

**Scale factors MUST be integers, never strings:**

```python
# ✅ CORRECT
RegistersKey.SCALE_FACTOR: 1

# ❌ WRONG - Never use strings
RegistersKey.SCALE_FACTOR: "I_AC_Current_SF"
RegistersKey.SCALE_FACTOR: "MPPT_DCA_SF"
```

**Scale Factor Logic:**

- If no scale factor specified in documentation: use `1`
- If scale factor references another register: use `1` (the application code handles dynamic scaling)
- Only use decimal values (like `0.01`) if explicitly documented as a fixed scale factor

### 4. Register Definition Template

```python
{
    RegistersKey.NAME: "[descriptive_name]",
    RegistersKey.FUNCTION_CODE: FunctionCodeKey.READ_HOLDING_REGISTERS,
    RegistersKey.START_REGISTER: [address],
    RegistersKey.NUM_OF_REGISTERS: [count],
    RegistersKey.DATA_TYPE: DataTypeKey.[type],
    RegistersKey.UNIT: "[unit_or_N/A]",
    RegistersKey.DESCRIPTION: "[clear_description]",
    RegistersKey.SCALE_FACTOR: [integer_value],
    RegistersKey.ENDIANNESS: EndiannessKey.BIG
},
```

### 5. Register Organization

Organize registers in logical blocks with clear section headers:

```python
# =============================================================================
# [SECTION NAME] (Registers [start]-[end])
# =============================================================================
```

Common sections:

- COMMON MODEL BLOCK
- INVERTER MODEL BLOCK
- MPPT EXTENSION MODEL
- METER MODEL(S)
- BATTERY MODEL

### 6. Naming Conventions

- Use descriptive, consistent naming: `I_AC_Current`, `M1_L1_Voltage`, `MPPT_Unit0_DCA`
- Prefix by section: `C_` (Common), `I_` (Inverter), `M1_` (Meter 1), `MPPT_` (MPPT)
- Use standard abbreviations: `DCA` (DC Amps), `DCV` (DC Volts), `DCW` (DC Watts)

### 7. Address & Register Count Rules

- **START_REGISTER**: Must be unique (no duplicates)
- **NUM_OF_REGISTERS**:
  - `1` for single 16-bit values
  - `2` for 32-bit values (U32)
  - `N` for strings (based on character count / 2)
- **Address validation**: Ensure addresses match documentation exactly

### 8. Quality Assurance Checklist

#### Before Completion:

- [ ] All scale factors are integers (no strings)
- [ ] All data types use valid `DataTypeKey` values
- [ ] No duplicate `START_REGISTER` addresses
- [ ] Register counts match data types (U32 = 2 registers, etc.)
- [ ] All addresses match source documentation
- [ ] Logical section organization with headers
- [ ] Consistent naming conventions

#### Validation Commands:

```python
# Check for duplicate registers
import re
from collections import Counter
pattern = r'RegistersKey\.START_REGISTER:\s*(\d+)'
matches = re.findall(pattern, content)
duplicates = [reg for reg, count in Counter(matches).items() if count > 1]

# Check for string scale factors
string_sf = re.findall(r'SCALE_FACTOR.*["\'].*["\']', content)
```

## Implementation Process

### Phase 1: Setup & Analysis

1. **Read Documentation**: Thoroughly review device MODBUS specification
2. **Identify Sections**: Map register ranges to logical blocks
3. **Create File Structure**: Set up imports and basic structure
4. **Plan Register Ranges**: Document address ranges for each section

### Phase 2: Register Definition (In Chunks)

**Process each section systematically:**

1. **Add Section Header**:

   ```python
   # =============================================================================
   # [SECTION NAME] (Registers [start]-[end])
   # =============================================================================
   ```

2. **Define Each Register**:

   - Copy address from documentation
   - Determine correct data type
   - Set scale factor to `1` (integer)
   - Add descriptive name and description
   - Verify register count matches data type

3. **Validate Section**:
   - Check for duplicates within section
   - Verify address sequence
   - Confirm data types are valid

### Phase 3: Quality Assurance

1. **Run Duplicate Check**: Ensure no duplicate `START_REGISTER` values
2. **Validate Scale Factors**: Confirm all are integers
3. **Data Type Verification**: Ensure all use valid `DataTypeKey` values
4. **Documentation Cross-Check**: Verify addresses match source documentation
5. **Test Import**: Ensure file imports without errors

### Phase 4: Integration

1. **Update Profile File**: Integrate with main profile implementation
2. **Test Register Ranges**: Verify MODBUS read ranges cover all definitions
3. **Validate Decoding**: Test with actual device data if available

## Error Prevention

### Common Mistakes to Avoid:

1. **String Scale Factors**: Never use string references for scale factors
2. **Invalid Data Types**: Only use types defined in `DataTypeKey`
3. **Duplicate Addresses**: Each `START_REGISTER` must be unique
4. **Wrong Register Counts**: U32 requires 2 registers, strings require proper calculation
5. **Missing Endianness**: Always specify `EndiannessKey.BIG` for MODBUS
6. **Inconsistent Naming**: Follow established naming conventions

### Debugging Steps:

1. Import the file in Python to check for syntax errors
2. Run duplicate register check script
3. Validate all enum references against `profile_keys.py`
4. Cross-reference addresses with source documentation
5. Test with actual MODBUS communication if possible

## Example Implementation Workflow

Given a device specification document:

1. **Extract register table** from documentation
2. **Identify major sections** (Common, Inverter, Meter, etc.)
3. **Create file with proper imports** and structure
4. **Implement each section in chunks**:
   - Start with Common/Identification registers
   - Add Inverter/Device-specific registers
   - Include any Extension/MPPT registers
   - Add Meter/Monitoring registers
5. **Validate each chunk** before proceeding
6. **Final quality assurance** pass
7. **Integration testing** with profile code

## Success Criteria

- ✅ Zero duplicate register addresses
- ✅ All scale factors are integers
- ✅ All data types are valid `DataTypeKey` values
- ✅ File imports without errors
- ✅ Register addresses match documentation
- ✅ Logical organization with clear sections
- ✅ Consistent naming conventions throughout
- ✅ Complete coverage of essential device registers

This systematic approach ensures robust, maintainable, and error-free MODBUS register definitions that integrate seamlessly with the existing codebase.
