# Dataset Description – Environmental Monitoring System

## 1. Introduction

For Assignment 2, the UCI Air Quality dataset has been selected to analyse environmental monitoring data using MongoDB.

The dataset contains hourly averaged measurements collected from an air-quality chemical multisensor device installed in a significantly polluted, road-level area within an Italian city.

The dataset includes pollution measurements, sensor responses and meteorological information. It is suitable for analysing hourly pollution patterns and investigating the reliability of environmental sensor data.

## 2. Dataset Source

- **Dataset Name:** Air Quality
- **Source:** UCI Machine Learning Repository
- **Dataset Link:** https://archive.ics.uci.edu/dataset/360/air
- **Original Creator:** Saverio Vito
- **Year:** 2008
- **DOI:** https://doi.org/10.24432/C59K5F
- **Original Number of Instances:** 9,358
- **Number of Features:** 15
- **Dataset Type:** Multivariate and time-series data

## 3. Data Collection Period

The dataset contains hourly averaged observations collected from March 2004 to February 2005.

The measurements were obtained using an array of five metal oxide chemical sensors embedded in an Air Quality Chemical Multisensor Device.

The pollution concentration reference measurements were provided by a co-located certified analyser.

## 4. Dataset Structure

The original dataset contains 15 features:

- Date and Time
- Five reference pollution measurements
- Five chemical sensor responses
- Temperature
- Relative Humidity
- Absolute Humidity

The dataset provides information about carbon monoxide, non-methane hydrocarbons, benzene, nitrogen oxides and nitrogen dioxide.

## 5. Meaning of Each Observation

Each observation represents an hourly averaged measurement recorded by the air-quality monitoring system.

The records contain pollution concentrations, chemical sensor responses and environmental conditions for the corresponding observation period.

## 6. Dataset Preparation

The original dataset was downloaded from the UCI Machine Learning Repository and examined before being imported into MongoDB.

The following preparation activities were performed:

1. The original dataset was inspected in Microsoft Excel.
2. The missing-value marker `-200` was identified in the numeric measurement columns.
3. The `-200` values were replaced with blank cells to represent missing measurements.
4. The Date and Time fields were retained.
5. A combined Date-Time field was created.
6. The cleaned CSV file was imported into MongoDB Compass.
7. Empty documents created during CSV import were identified and removed.
8. The combined Date-Time field was corrected in MongoDB to follow the format `YYYY-MM-DD HH:MM:SS`.

The original dataset was preserved separately from the cleaned working dataset.

## 7. MongoDB Database Details

- **Database Name:** `air_quality_db`
- **Collection Name:** `air_quality_records`
- **Working Collection Count:** 9,357 documents

The UCI repository reports 9,358 original instances, whereas the working MongoDB collection contains 9,357 documents. The one-record difference has not been conclusively reconciled and is disclosed as a dataset limitation.

During the initial CSV import, 114 empty documents were also created. These contained only the MongoDB `_id` field and were deleted after validation.

## 8. Missing Values

The original UCI dataset uses `-200` to indicate missing measurements.

These values were converted to blanks during preparation. Missing readings were not replaced with zero because zero would represent an actual measurement.

The analysis identified substantial missingness in some variables, particularly NMHC(GT), which had 8,443 missing readings in the working collection.

## 9. Dataset Licence and Usage

The UCI dataset page displays a Creative Commons Attribution 4.0 International (CC BY 4.0) licence. However, its dataset description also states that the data are intended exclusively for research purposes and exclude commercial use.

For this academic assignment, the dataset is used for educational and non-commercial analysis. The original source and creator are acknowledged.

Users should review the UCI dataset page and its licence information before any other use or redistribution.

## 10. Purpose of the Analysis

The dataset is used to investigate two business problems:

**Business Problem 1 – Air Pollution Pattern Analysis**

To identify hourly variations in CO, NOx and NO2 measurements and determine periods with higher average pollution readings.

**Business Problem 2 – Sensor Data Reliability Analysis**

To identify missing measurements, calculate data availability and investigate common missing-data patterns across sensor variables.

## 11. Limitations

- The dataset represents measurements from one monitoring station in an Italian city.
- The data were collected between March 2004 and February 2005 and do not represent current air-quality conditions.
- Missing readings affect the number of observations available for analysis.
- NMHC(GT) has particularly high missingness.
- The working collection contains one fewer document than the instance count reported by UCI.
- The results identify patterns in the available data and do not establish the causes of pollution changes or missing readings.

## 12. Conclusion

The UCI Air Quality dataset provides a useful foundation for analysing environmental measurements and sensor data quality.

MongoDB was used to store, validate and analyse the data through queries and aggregation pipelines. The analysis supports the identification of hourly pollution patterns and data availability issues that may be relevant to environmental monitoring departments.

## Reference

Vito, S. (2008). *Air Quality*. UCI Machine Learning Repository. https://doi.org/10.24432/C59K5F