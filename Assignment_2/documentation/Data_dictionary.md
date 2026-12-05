# Data Dictionary – Environmental Monitoring System

## 1. Introduction

A data dictionary describes the variables stored in a dataset, their meanings, data types and measurement units.

The UCI Air Quality dataset contains 15 original variables relating to air pollution, chemical sensor responses and meteorological conditions.

The following dictionary explains each variable used in the MongoDB collection.

## 2. Original Dataset Variables

| No. | Variable Name | Description | Unit |
|---:|---|---|---|
| 1 | Date | Date on which the observation was recorded | DD/MM/YYYY |
| 2 | Time | Time at which the observation was recorded | HH:MM:SS |
| 3 | CO(GT) | True hourly averaged carbon monoxide concentration measured by the reference analyser | mg/m³ |
| 4 | PT08.S1(CO) | Hourly averaged response from the tin oxide sensor, nominally targeting CO | Sensor response |
| 5 | NMHC(GT) | True hourly averaged concentration of non-methane hydrocarbons | µg/m³ |
| 6 | C6H6(GT) | True hourly averaged benzene concentration | µg/m³ |
| 7 | PT08.S2(NMHC) | Hourly averaged response from the titania sensor, nominally targeting NMHC | Sensor response |
| 8 | NOx(GT) | True hourly averaged nitrogen oxides concentration | ppb |
| 9 | PT08.S3(NOx) | Hourly averaged response from the tungsten oxide sensor, nominally targeting NOx | Sensor response |
| 10 | NO2(GT) | True hourly averaged nitrogen dioxide concentration | µg/m³ |
| 11 | PT08.S4(NO2) | Hourly averaged response from the tungsten oxide sensor, nominally targeting NO2 | Sensor response |
| 12 | PT08.S5(O3) | Hourly averaged response from the indium oxide sensor, nominally targeting O3 | Sensor response |
| 13 | T | Temperature recorded at the monitoring station | °C |
| 14 | RH | Relative humidity recorded at the monitoring station | % |
| 15 | AH | Absolute humidity recorded at the monitoring station | As supplied by source |

## 3. Additional Field Created During Data Preparation

| Field Name | Description | Format |
|---|---|---|
| Date-Time | Combined date and time of the observation | YYYY-MM-DD HH:MM:SS |

The Date-Time field was created by combining the original Date and Time fields. It was added to make time-based filtering and analysis easier.

## 4. MongoDB Field Structure

The database is named:

`air_quality_db`

The collection is named:

`air_quality_records`

During CSV import through MongoDB Compass, the five PT08 variable names containing periods were interpreted as nested fields under the `PT08` object.

Their MongoDB paths are:

| Original Variable | MongoDB Field Path |
|---|---|
| PT08.S1(CO) | `PT08.S1(CO)` |
| PT08.S2(NMHC) | `PT08.S2(NMHC)` |
| PT08.S3(NOx) | `PT08.S3(NOx)` |
| PT08.S4(NO2) | `PT08.S4(NO2)` |
| PT08.S5(O3) | `PT08.S5(O3)` |

For example, the sensor response for PT08.S1(CO) is accessed in an aggregation expression using:

`"$PT08.S1(CO)"`

## 5. Data Type Classification

The variables can be classified as follows:

| Variable | Classification |
|---|---|
| Date | Date / temporal |
| Time | Time / temporal |
| CO(GT) | Numeric |
| PT08.S1(CO) | Numeric sensor response |
| NMHC(GT) | Numeric |
| C6H6(GT) | Numeric |
| PT08.S2(NMHC) | Numeric sensor response |
| NOx(GT) | Numeric |
| PT08.S3(NOx) | Numeric sensor response |
| NO2(GT) | Numeric |
| PT08.S4(NO2) | Numeric sensor response |
| PT08.S5(O3) | Numeric sensor response |
| T | Numeric |
| RH | Numeric |
| AH | Numeric |
| Date-Time | Combined temporal field stored as a string |

## 6. Missing Value Representation

The original dataset uses `-200` as a marker for missing measurements.

During data preparation, these values were converted into blank cells. MongoDB Compass did not retain the blank CSV values as numeric measurements, so the corresponding fields are absent from those documents.

In MongoDB, missing fields were identified using `$exists` and `$type` checks.

Missing measurements were not treated as zero.

## 7. Important Notes

- The five PT08 fields represent chemical sensor responses, not direct reference-analyser concentration measurements.
- Variables marked GT represent reference measurements supplied by the certified analyser.
- CO, NMHC, C6H6, NOx and NO2 have different measurement units. Their numerical values should not be compared directly without considering those units.
- Temperature readings below zero are valid when they represent actual temperatures.
- Missing values must be excluded from calculations where a valid numeric reading is required.

## 8. Reference

Vito, S. (2008). *Air Quality*. UCI Machine Learning Repository. https://doi.org/10.24432/C59K5F