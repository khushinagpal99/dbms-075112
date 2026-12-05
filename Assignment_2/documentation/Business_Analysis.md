# Business Analysis – Environmental Monitoring System

## 1. Introduction

This assignment analyses an Air Quality dataset using MongoDB. The dataset contains hourly environmental measurements collected at an Italian road-level monitoring station between March 2004 and February 2005.

The purpose of the analysis is to identify air pollution patterns and evaluate the reliability of the collected sensor data.

Two business problems have been investigated:

1. Air Pollution Pattern Analysis
2. Sensor Data Reliability Analysis

MongoDB aggregation pipelines were used to filter, group, calculate averages, identify missing readings and examine data availability.

---

## 2. Business Problem 1 – Air Pollution Pattern Analysis

### 2.1 Problem Statement

Environmental monitoring departments need to understand how air pollutant concentrations vary throughout the day. Identifying periods with higher average pollution readings can help monitoring officers decide when additional monitoring may be required.

This analysis examines hourly averages of:

- Carbon Monoxide (CO)
- Nitrogen Oxides (NOx)
- Nitrogen Dioxide (NO2)

### 2.2 Stakeholder

The primary stakeholders are environmental monitoring officers and pollution-control authorities.

### 2.3 Business Decision

The analysis aims to identify the hours with the highest and lowest average pollution readings so that monitoring resources can be planned more effectively.

### 2.4 Dataset Fields Used

| Field | Purpose |
|---|---|
| Date | Date of observation |
| Time | Time of observation |
| CO(GT) | Carbon monoxide measurement |
| NOx(GT) | Nitrogen oxides measurement |
| NO2(GT) | Nitrogen dioxide measurement |

### 2.5 Analysis and Findings

**A. Average CO by Hour**

The first aggregation pipeline calculated the average CO reading for each hour of the day.

Findings:

- Highest average CO: 3.73 at 7 PM (Hour 19).
- Lowest average CO: 0.71 at 5 AM (Hour 5).
- The highest average was calculated using 334 valid readings.
- The lowest average was calculated using 317 valid readings.

The results indicate that average CO readings were higher during the evening than during the early morning hours in this dataset.

**B. Average NOx and NO2 by Hour**

The second aggregation pipeline calculated the average NOx and NO2 readings for each hour. Only records containing valid numeric readings for both pollutants were included.

The results were sorted separately by Average_NOx and Average_NO2 to identify the highest and lowest averages.

| Measurement | Highest average | Hour | Lowest average | Hour |
|---|---:|---|---:|---|
| NOx | 364.00 | 7 PM | 81.15 | 4 AM |
| NO2 | 150.09 | 7 PM | 58.62 | 4 AM |

Additional details:

- The highest NOx average was calculated using 337 valid readings.
- The highest NO2 average was calculated using 337 valid readings.
- The lowest NOx average was calculated using 332 valid readings.
- The lowest NO2 average was calculated using 332 valid readings.

### 2.6 Interpretation

The analysis shows that all three pollutants examined had higher average readings during evening hours than during their respective lowest-reading hours.

CO recorded its highest average at 7 PM and its lowest at 5 AM. Both NOx and NO2 recorded their highest averages at 7 PM and their lowest averages at 4 AM.

These findings suggest that evening hours may require closer environmental monitoring. However, the analysis identifies patterns in the available data and does not establish the reasons behind the higher concentrations.

### 2.7 Business Recommendation

The environmental monitoring department could:

- Consider closer monitoring during evening hours, particularly around 7 PM.
- Continue monitoring early-morning readings to establish whether lower concentrations are consistent.
- Use hourly pollution trends to support future monitoring schedules.
- Investigate possible contributing factors using additional traffic, weather and location data before making decisions about pollution-control measures.

---

## 3. Business Problem 2 – Sensor Data Reliability Analysis

### 3.1 Problem Statement

Environmental monitoring departments depend on reliable sensor readings to understand pollution levels. Missing measurements can affect the accuracy of analysis and the decisions made using the collected data.

This analysis examines missing readings, valid readings, data availability and common missing-data patterns.

### 3.2 Stakeholder

The main stakeholders are environmental monitoring officers, data analysts and sensor maintenance personnel.

### 3.3 Business Decision

The objective is to identify variables with poor data availability and determine whether missing readings occur together across multiple sensor measurements.

The findings can help the department identify areas requiring further data-quality investigation.

### 3.4 Dataset Fields Used

The analysis covers the following variables:

- CO(GT)
- NMHC(GT)
- C6H6(GT)
- NOx(GT)
- NO2(GT)
- Five PT08 sensor measurements
- Temperature (T)
- Relative Humidity (RH)
- Absolute Humidity (AH)
- Date and Time

### 3.5 Missing Data Analysis

The first aggregation pipeline calculated the number of missing readings for selected variables.

The working MongoDB collection contained 9,357 records.

| Variable | Missing readings | Missing percentage |
|---|---:|---:|
| CO(GT) | 1,683 | 17.99% |
| NMHC(GT) | 8,443 | 90.23% |
| C6H6(GT) | 366 | 3.91% |
| NOx(GT) | 1,639 | 17.52% |
| NO2(GT) | 1,642 | 17.55% |
| Temperature (T) | 366 | 3.91% |
| Relative Humidity (RH) | 366 | 3.91% |
| Absolute Humidity (AH) | 366 | 3.91% |

Each of the five PT08 sensor measurements also had 366 missing readings.

**Key observation:**

NMHC(GT) had the highest number of missing readings, with 8,443 missing values, representing approximately 90.23% of the working dataset.

This makes NMHC(GT) less suitable for analysis that requires a large number of complete observations.

### 3.6 Common Missing-Data Pattern

A separate aggregation pipeline examined whether multiple sensor measurements were missing in the same records.

The analysis checked the five PT08 sensor measurements along with temperature, relative humidity and absolute humidity.

Results:

- Total records: 9,357
- Records with all eight measurements missing: 366
- Percentage of records affected: 3.91%

This indicates that the five PT08 measurements and the three meteorological measurements were missing together in 366 records.

The common missing-data pattern may indicate a shared data-collection gap. However, the available dataset does not establish the exact cause.

### 3.7 Valid Sensor Readings

The next aggregation pipeline calculated the number of valid numeric readings for each selected variable.

| Variable | Valid readings |
|---|---:|
| CO(GT) | 7,674 |
| NMHC(GT) | 914 |
| C6H6(GT) | 8,991 |
| NOx(GT) | 7,718 |
| NO2(GT) | 7,715 |
| Temperature (T) | 8,991 |
| Relative Humidity (RH) | 8,991 |
| Absolute Humidity (AH) | 8,991 |

The valid readings and missing readings for each variable add up to the total of 9,357 records.

### 3.8 Sensor Data Availability

Data availability was calculated using the following formula:

**Data Availability (%) = (Valid Readings / Total Readings) × 100**

The results were:

| Variable | Data availability |
|---|---:|
| CO(GT) | 82.01% |
| NMHC(GT) | 9.77% |
| C6H6(GT) | 96.09% |
| NOx(GT) | 82.48% |
| NO2(GT) | 82.45% |
| Temperature (T) | 96.09% |
| Relative Humidity (RH) | 96.09% |
| Absolute Humidity (AH) | 96.09% |

**Key observation:**

C6H6(GT), temperature, relative humidity and absolute humidity had the highest availability at approximately 96.09%.

NMHC(GT) had the lowest availability at approximately 9.77%.

This suggests that NMHC(GT) requires particular attention before it can be relied upon for further analysis.

### 3.9 Common Data Gaps by Hour

A further aggregation pipeline grouped the common missing-data records by hour.

The percentage of common gaps was calculated as:

**Common Gap Percentage = (Records with All Eight Measurements Missing / Total Records for that Hour) × 100**

Findings:

- Highest common-gap percentage: 4.87% at 7 PM (Hour 19).
- Lowest common-gap percentage: 3.08% at 9 AM (Hour 9).
- Common gaps were observed across different hours rather than being concentrated in one particular period.

The difference between the highest and lowest hourly percentages was approximately 1.79 percentage points.

This indicates some variation in missing-data frequency across the day, but the gaps were relatively distributed throughout the 24-hour period.

### 3.10 Interpretation

The sensor reliability analysis highlights differences in data availability across the measured variables.

NMHC(GT) has substantially lower availability than the other variables, making it less reliable for analyses requiring complete readings.

Additionally, 366 records have all five PT08 measurements and the three meteorological measurements missing simultaneously. This common pattern may indicate a shared interruption or gap in data collection.

The hourly analysis shows that common missing-data records occur throughout the day. Although 7 PM has the highest percentage, the difference between hourly percentages is relatively small.

### 3.11 Business Recommendation

The environmental monitoring department should consider the following actions:

- Investigate the reason behind the high missing-data percentage for NMHC(GT).
- Examine the 366 records in which all eight measurements are missing together.
- Review sensor maintenance and data-collection procedures.
- Monitor data availability regularly to identify recurring gaps.
- Avoid relying heavily on variables with very low data availability when making analytical decisions.
- Preserve missing values rather than replacing them with zero, as zero would represent an actual measurement and could distort the analysis.

---

## 4. Overall Business Recommendations

Based on both business problems, the following recommendations can be considered:

1. **Improve monitoring schedules:** Use the observed evening pollution patterns to identify periods that may benefit from closer monitoring.

2. **Investigate data gaps:** Examine the common missing-data records to understand whether they are associated with a shared collection issue.

3. **Prioritise data quality:** Pay particular attention to NMHC(GT), which has only 9.77% data availability.

4. **Maintain data validation procedures:** Continue checking missing values, valid numeric readings and date-time consistency before performing further analysis.

5. **Use additional information:** Combine air-quality measurements with other relevant information, such as traffic and weather data, before drawing conclusions about the causes of pollution patterns.

---

## 5. Limitations of the Analysis

The findings should be interpreted with the following limitations:

- The dataset represents measurements from one monitoring station in Italy.
- The observations cover March 2004 to February 2005 and do not represent current air-quality conditions.
- Missing readings reduce the number of observations available for certain calculations.
- NMHC(GT) has particularly low data availability, limiting its usefulness.
- The hourly averages describe observed patterns and do not establish causal relationships.
- The analysis does not include additional factors such as traffic volume, industrial activity or detailed weather conditions.
- The working MongoDB collection contains 9,357 records, while the UCI dataset page reports 9,358 instances. The one-record difference has not been conclusively reconciled and should be considered when interpreting the results.

---

## 6. Conclusion

This assignment used MongoDB aggregation pipelines to investigate two business problems related to environmental monitoring.

The first analysis identified hourly pollution patterns. CO, NOx and NO2 recorded their highest average readings during evening hours, with the highest averages for all three occurring at 7 PM.

The second analysis examined sensor data reliability. It identified substantial missingness in NMHC(GT), high availability in several other variables and 366 records with a common missing-data pattern across eight measurements.

Overall, the findings demonstrate how MongoDB can be used to analyse environmental data, identify patterns and support data-quality investigations. The results can help environmental monitoring departments plan further investigations and improve their monitoring processes, while recognising the limitations of the available dataset.