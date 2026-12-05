# Business Problem 2: Sensor Data Reliability Analysis

## 1. Introduction

Reliable sensor readings are essential for environmental monitoring. Missing or incomplete measurements can affect the accuracy of pollution analysis and the decisions made by environmental monitoring authorities.

This analysis evaluates the availability and completeness of eight environmental measurement variables in the Air Quality dataset using MongoDB aggregation pipelines.

## 2. Business Problem

The Environmental Monitoring Department needs to identify which measurements have the highest levels of missing data and whether missing readings occur together or vary by hour.

The purpose is to identify potentially unreliable measurements and recommend areas requiring further investigation or maintenance.

## 3. Stakeholder and Decision

**Stakeholder:** Environmental Monitoring Department and sensor maintenance personnel.

**Decision:** Identify measurements requiring closer inspection, data-quality monitoring or further investigation.

## 4. Dataset and Fields Used

The analysis uses 9,357 records from the imported Air Quality collection.

The following variables were examined:

- CO(GT): Carbon monoxide concentration.
- NMHC(GT): Non-methanic hydrocarbons.
- C6H6(GT): Benzene concentration.
- NOx(GT): Nitrogen oxides concentration.
- NO2(GT): Nitrogen dioxide concentration.
- T: Temperature.
- RH: Relative humidity.
- AH: Absolute humidity.

The five PT08 sensor measurements were also examined to identify common missing-data patterns.

## 5. Missing Data Analysis

The initial aggregation identified the following missing readings:

| Measurement | Missing readings | Missing percentage |
|---|---:|---:|
| CO | 1,683 | 17.99% |
| NMHC | 8,443 | 90.23% |
| C6H6 | 366 | 3.91% |
| NOx | 1,639 | 17.52% |
| NO2 | 1,642 | 17.55% |
| Temperature | 366 | 3.91% |
| Humidity | 366 | 3.91% |
| Absolute Humidity | 366 | 3.91% |

NMHC had the highest missing-data percentage at 90.23%. This indicates that the variable has very limited data availability and should not be relied upon for strong conclusions without further verification.

## 6. Common Missing-Data Pattern

An aggregation pipeline checked whether the five PT08 sensor measurements and the three environmental variables were missing simultaneously.

The query identified 366 records in which all eight measurements were missing.

This represents:

**366 / 9,357 × 100 = 3.91%**

The simultaneous absence of these measurements suggests a common data-collection gap rather than eight unrelated missing-value events. However, the available dataset does not establish the actual reason for the missing records.

## 7. Valid Readings and Data Availability

The valid-reading analysis produced the following results:

| Measurement | Valid readings | Availability |
|---|---:|---:|
| CO | 7,674 | 82.01% |
| NMHC | 914 | 9.77% |
| C6H6 | 8,991 | 96.09% |
| NOx | 7,718 | 82.48% |
| NO2 | 7,715 | 82.45% |
| Temperature | 8,991 | 96.09% |
| Humidity | 8,991 | 96.09% |
| Absolute Humidity | 8,991 | 96.09% |

The valid and missing readings add up to 9,357 for every variable, confirming consistency in the calculated counts.

C6H6 and the three meteorological variables have the highest data availability at 96.09%. NMHC has the lowest availability at only 9.77%.

## 8. Hourly Common Data-Gap Analysis

The hourly aggregation examined the distribution of the 366 records with all eight measurements missing.

The highest common-gap percentage occurred at 7 PM:

- Total readings: 390
- Common missing records: 19
- Gap percentage: 4.87%

The lowest common-gap percentage occurred at 9 AM:

- Total readings: 390
- Common missing records: 12
- Gap percentage: 3.08%

The difference between the highest and lowest hourly percentages is approximately 1.79 percentage points.

The results indicate that common missing records are distributed across different hours, with relatively modest hourly variation. They do not establish that a particular hour causes sensor problems.

## 9. Business Interpretation

The analysis identifies NMHC as the least reliable variable in terms of data availability. With only 9.77% valid readings, it should be excluded from major conclusions unless its missing data can be recovered or independently verified.

CO, NOx and NO2 have approximately 82% availability and remain usable for analysis, provided missing observations are acknowledged.

C6H6, temperature, relative humidity and absolute humidity have comparatively high availability.

The 366 simultaneous missing records suggest that a shared interruption or data-collection issue may have affected several measurements. The maintenance team should investigate these records against sensor logs and data-collection records before determining the cause.

## 10. Recommendations

1. Investigate the reason behind the 366 records with simultaneous missing measurements.
2. Prioritise NMHC data-quality checks because of its very low availability.
3. Monitor CO, NOx and NO2 measurements for recurring missing readings.
4. Introduce automated checks to flag missing or incomplete sensor observations.
5. Maintain regular sensor inspection and data-validation procedures.
6. Preserve missing values as missing rather than replacing them with zero, since zero would represent a different measurement.

## 11. Limitations

- The analysis uses observations from one monitoring station.
- Missing readings do not necessarily prove that a physical sensor failed.
- The dataset does not provide sufficient evidence to identify the cause of simultaneous missing records.
- NMHC has very limited availability, restricting its usefulness.
- Hourly patterns describe the available dataset and should not be treated as proof of recurring future sensor behaviour.

## 12. Conclusion

The sensor reliability analysis shows that data availability differs substantially across environmental measurements. NMHC has the highest proportion of missing readings, while C6H6 and the meteorological variables have the highest availability.

The identification of 366 records with simultaneous missing measurements provides an important indication of a possible common data-collection gap. These findings can help environmental monitoring authorities prioritise data-quality checks and investigate potential sensor or collection-system issues.