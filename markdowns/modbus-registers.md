## Register Reference Tables by Make

The following tables have 4 fields in common:

- **type** - This is the type of the data model (e.g., "PV", "Battery", "Meter").
- **make** - This is the manufacturer/brand of the device.
- **timestamp** - This is the timestamp of the start of the reading (milliseconds).
- **read_time_ms** - Time taken to complete the reading (milliseconds).

### PV Register Table

| Field               | Unit | Description                   | Huawei | Sungrow | Solis       | Deye    | SolarEdge | SMA   |
| ------------------- | ---- | ----------------------------- | ------ | ------- | ----------- | ------- | --------- | ----- |
| type                | str  | Object type ("PV")            | -      | -       | -           | -       | -         | -     |
| make                | str  | Manufacturer/brand            | -      | -       | -           | -       | -         | -     |
| timestamp           | int  | Timestamp (ms)                | -      | -       | -           | -       | -         | -     |
| read_time_ms        | int  | Elapsed time for reading (ms) | -      | -       | -           | -       | -         | -     |
| rated_power_W       | W    | Rated Power                   | 30073  | 5000    | -           | 20      | -         | 30231 |
| W                   | W    | PV Active Power               | 32064  | 5016    | 33057-33058 | 672-675 | 40083     | 30983 |
| mppt1_V             | V    | MPPT1 Voltage                 | 32016  | 5010    | 33049       | 676     | 40141     | 30771 |
| mppt1_A             | A    | MPPT1 Current                 | 32017  | 5011    | 33050       | 677     | 40140     | 30769 |
| mppt2_V             | V    | MPPT2 Voltage                 | 32018  | 5012    | 33051       | 678     | 40161     | 30959 |
| mppt2_A             | A    | MPPT2 Current                 | 32019  | 5013    | 33052       | 679     | 40160     | 30957 |
| heatsink_C          | °C   | Heatsink Temperature          | 32087  | 5007    | 33093       | 541     | 40103     | 30953 |
| total_generation_Wh | Wh   | Total Energy Generated        | 32106  | 13002   | 33029-33030 | 534     | 40093     | 30513 |

### Battery Register Table

| Field              | Unit     | Description                   | Huawei | Sungrow | Solis       | Deye | SolarEdge | SMA   |
| ------------------ | -------- | ----------------------------- | ------ | ------- | ----------- | ---- | --------- | ----- |
| type               | str      | Object type ("Battery")       | -      | -       | -           | -    | -         | -     |
| make               | str      | Manufacturer/brand            | -      | -       | -           | -    | -         | -     |
| timestamp          | int      | Timestamp (ms)                | -      | -       | -           | -    | -         | -     |
| read_time_ms       | int      | Elapsed time for reading (ms) | -      | -       | -           | -    | -         | -     |
| W                  | W        | Battery Power                 | 37001  | 13021   | 33149       | 590  | -         | 30853 |
| A                  | A        | Battery Current               | 37021  | 13020   | 33134       | 591  | -         | 30843 |
| V                  | V        | Battery Voltage               | 37003  | 13019   | 33133       | 587  | -         | 30851 |
| SoC_nom_fract      | fraction | State of Charge               | 37004  | 13022   | 33139       | 588  | -         | 30845 |
| heatsink_C         | °C       | Battery Temperature           | 37022  | 13024   | 33096       | 217  | -         | 30849 |
| total_charge_Wh    | Wh       | Total Energy Charged          | 37066  | 13026   | 33161-33162 | 516  | -         | 34661 |
| total_discharge_Wh | Wh       | Total Energy Discharged       | 37068  | 13040   | 33165-33166 | 518  | -         | 34665 |

### Meter Register Table

| Field           | Unit | Description                   | Huawei | Sungrow | Solis       | Deye | SolarEdge | SMA   |
| --------------- | ---- | ----------------------------- | ------ | ------- | ----------- | ---- | --------- | ----- |
| type            | str  | Object type ("Meter")         | -      | -       | -           | -    | -         | -     |
| make            | str  | Manufacturer/brand            | -      | -       | -           | -    | -         | -     |
| timestamp       | int  | Timestamp (ms)                | -      | -       | -           | -    | -         | -     |
| read_time_ms    | int  | Elapsed time for reading (ms) | -      | -       | -           | -    | -         | -     |
| W               | W    | Meter Active Power            | 37113  | 5035    | 33263       | 619  | 40206     | 30867 |
| Hz              | Hz   | Grid Frequency                | 37118  | 5035    | 33282       | 609  | 40204     | 30803 |
| L1_V            | V    | L1 Phase Voltage              | 37101  | 5018    | 33251       | 598  | 40196     | 30783 |
| L1_A            | A    | L1 Phase Current              | 37107  | 13030   | 33252       | 610  | 40191     | 30797 |
| L1_W            | W    | L1 Phase Power                | 37132  | 5602    | 33257-33258 | 616  | 40207     | 30777 |
| L2_V            | V    | L2 Phase Voltage              | 37103  | 5019    | 33253       | 599  | 40197     | 30785 |
| L2_A            | A    | L2 Phase Current              | 37109  | 13031   | 33254       | 611  | 40192     | 30799 |
| L2_W            | W    | L2 Phase Power                | 37134  | 5604    | 33259-33260 | 617  | 40208     | 30779 |
| L3_V            | V    | L3 Phase Voltage              | 37105  | 5020    | 33255       | 600  | 40198     | 30787 |
| L3_A            | A    | L3 Phase Current              | 37111  | 13032   | 33256       | 612  | 40193     | 30801 |
| L3_W            | W    | L3 Phase Power                | 37136  | 5606    | 33261-33262 | 618  | 40209     | 30781 |
| total_import_Wh | Wh   | Total Energy Imported         | 37121  | 13033   | 33283-33284 | 522  | 40234     | 30577 |
| total_export_Wh | Wh   | Total Energy Exported         | 37119  | 13033   | 33285-33286 | 524  | 40226     | 30579 |
