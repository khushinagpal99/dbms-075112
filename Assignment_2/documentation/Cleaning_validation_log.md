# Data Cleaning and Validation Log – Environmental Monitoring System

## 1. Introduction

Data cleaning and validation are important steps in database management. They help improve data quality by identifying missing values, correcting formatting problems and removing unwanted records.

For this assignment, the UCI Air Quality dataset was cleaned using Microsoft Excel and MongoDB Compass.

The purpose of this process was to prepare the dataset for accurate analysis using MongoDB queries and aggregation pipelines.

## 2. Dataset Information Before Cleaning

| Description | Details |
|---|---|
| Dataset Name | UCI Air Quality |
| Original Source | UCI Machine Learning Repository |
| Original Instances Reported by UCI | 9,358 |
| Original Features | 15 |
| Data Collection Period | March 2004 – February 2005 |
| Missing Value Marker | -200 |
| Working Database | air_quality_db |
| Collection Name | air_quality_records |

The original dataset was inspected in Microsoft Excel before being imported into MongoDB.

## 3. Data Cleaning Activities

### 3.1 Identification of Missing Values

The original dataset uses `-200` to represent missing measurements.

During the initial inspection, missing-value markers and blank cells were identified across the 13 numeric measurement variables.

The affected variables included:

- CO(GT)
- PT08.S1(CO)
- NMHC(GT)
- C6H6(GT)
- PT08.S2(NMHC)
- NOx(GT)
- PT08.S3(NOx)
- NO2(GT)
- PT08.S4(NO2)
- PT08.S5(O3)
- T
- RH
- AH

### 3.2 Replacement of Missing-Value Markers

The `-200` values were replaced with blank cells in the cleaned Excel dataset.

This was done because `-200` represents a missing measurement rather than an actual pollution or environmental reading.

Missing values were not replaced with zero because doing so would incorrectly treat missing observations as valid measurements.

### 3.3 Preservation of Original Data

The original downloaded dataset was retained separately.

A cleaned working copy was created and saved as:

`AirQuality_Cleaned.xlsx`

The cleaned file was then exported as:

`AirQuality_Cleaned.csv`

### 3.4 Date and Time Preparation

The original Date and Time fields were retained.

An additional field named `Date-Time` was created by combining the date and time.

During initial preparation, the combined field contained incorrect time formatting. This was corrected in MongoDB using an update operation that reconstructed the field from the original Date and Time values.

The corrected format was:

`YYYY-MM-DD HH:MM:SS`

Example:

`2004-03-10 18:00:00`

### 3.5 MongoDB Import Validation

The cleaned CSV file was imported into:

- Database: `air_quality_db`
- Collection: `air_quality_records`

The initial import created 9,471 documents.

A validation query identified 114 empty documents containing only the MongoDB `_id` field.

These empty documents were removed using `deleteMany()`.

After deletion, the collection contained:

**9,357 documents.**

The collection count was checked again using `countDocuments()`.

## 4. Data Validation Activities and Results

### 4.1 Total Document Count

The following MongoDB command was used:

```javascript
db.air_quality_records.countDocuments()
```

**Result:**

9,357 documents.

This represents the final working collection count after removing the 114 empty import-generated documents.

### 4.2 Validation of Missing CO(GT) Values

The following queries were used to identify records with and without the CO(GT) field:

```javascript
db.air_quality_records.countDocuments({
  "CO(GT)": { $exists: false }
})
```

Result: 1,683 missing records.

```javascript
db.air_quality_records.countDocuments({
  "CO(GT)": { $exists: true }
})
```

Result: 7,674 records containing the field.

The results add up to the total working collection count:

1,683 + 7,674 = 9,357.

### 4.3 Missing Values Across Selected Variables

An aggregation pipeline using `$group`, `$sum`, `$cond` and `$type` was used to calculate missing values across eight selected variables.

The results were:

| Variable | Missing Readings |
|---|---:|
| CO(GT) | 1,683 |
| NMHC(GT) | 8,443 |
| C6H6(GT) | 366 |
| NOx(GT) | 1,639 |
| NO2(GT) | 1,642 |
| T | 366 |
| RH | 366 |
| AH | 366 |

Each of the five PT08 sensor variables also had 366 missing readings.

### 4.4 Common Missing-Data Validation

A separate aggregation pipeline checked whether all five PT08 sensor fields and the three meteorological fields were missing together.

The fields checked were:

- PT08.S1(CO)
- PT08.S2(NMHC)
- PT08.S3(NOx)
- PT08.S4(NO2)
- PT08.S5(O3)
- T
- RH
- AH

**Result:**

366 records had all eight fields missing.

This represents approximately 3.91% of the working collection.

The result indicates a common missing-data pattern. However, the exact reason for these missing measurements could not be established from the dataset.

### 4.5 Valid Numeric Readings

The `$isNumber` operator was used to count valid numeric readings.

| Variable | Valid Readings |
|---|---:|
| CO(GT) | 7,674 |
| NMHC(GT) | 914 |
| C6H6(GT) | 8,991 |
| NOx(GT) | 7,718 |
| NO2(GT) | 7,715 |
| T | 8,991 |
| RH | 8,991 |
| AH | 8,991 |

The valid readings and missing readings add up to 9,357 for each of these variables.

### 4.6 Date-Time Format Validation

A regular-expression query was used to check whether the combined Date-Time field followed the required format.

Expected format:

`YYYY-MM-DD HH:MM:SS`

The validation query was:

```javascript
db.air_quality_records.countDocuments({
  "Date-Time": {
    $not: /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/
  }
})
```

**Result: 0**

No records failed this date-time format check.

This validation checks the structure of the date-time string, not whether every date and time represents a valid calendar value.

### 4.7 Duplicate Record Check

The Date and Time combination was checked in Microsoft Excel to identify duplicate observations.

No duplicate Date-Time combinations were identified during this check.

## 5. Summary of Cleaning and Validation

| Validation Activity | Result | Status |
|---|---|---|
| Identification of missing-value markers | `-200` values identified | Completed |
| Replacement of `-200` | Replaced with blanks | Completed |
| Preservation of original dataset | Original copy retained | Completed |
| CSV import into MongoDB | Imported into air_quality_db | Completed |
| Removal of empty import-generated documents | 114 removed | Completed |
| Final document count | 9,357 | Verified |
| CO(GT) missing-value check | 1,683 missing | Verified |
| Common missing-data check | 366 records | Verified |
| Date-Time correction | Corrected to required format | Completed |
| Date-Time format validation | 0 format failures | Verified |
| Duplicate Date-Time check | No duplicates identified in Excel | Completed |

## 6. Dataset Count Discrepancy

The UCI Machine Learning Repository reports 9,358 original instances.

However, the final MongoDB working collection contains 9,357 documents.

The difference of one record has not been conclusively reconciled. Therefore, the working collection count of 9,357 has been used consistently for the MongoDB analysis.

The 114 empty documents created during the initial import were separate import-generated records and were removed before the final count was established.

## 7. Data Quality Observations

The validation process identified the following data-quality issues:

1. Several measurement variables contained missing values.
2. NMHC(GT) had particularly high missingness, with 8,443 missing readings.
3. A common pattern of missing measurements was found in 366 records across eight fields.
4. The Date-Time field required correction after initial preparation.
5. The MongoDB import initially generated 114 empty documents.
6. The final working collection count differs by one record from the original instance count reported by UCI.

These issues were documented rather than hidden or replaced with assumed values.

## 8. Limitations of Cleaning

Although several cleaning and validation activities were completed, the dataset still contains missing measurements.

The missing values were retained as absent fields rather than being estimated or replaced.

The Date-Time format check confirms the expected string structure but does not independently validate every calendar date.

The one-record difference between the UCI instance count and the MongoDB working collection count remains unresolved.

Therefore, the dataset is prepared for the assignment's analysis but should not be described as completely free from data-quality issues.

## 9. Conclusion

The cleaning and validation process prepared the Air Quality dataset for analysis using MongoDB.

Missing-value markers were converted into blanks, empty import-generated documents were removed, the Date-Time field was corrected and validation queries were performed.

The final MongoDB collection contains 9,357 documents.

The validation results also identified significant missingness in NMHC(GT) and common missing-data patterns across eight measurement fields.

These findings were considered during the two business analyses to ensure that the conclusions were based on the available valid readings rather than assumed or fabricated values.

## 10. Dataset Reference

Vito, S. (2008). *Air Quality*. UCI Machine Learning Repository.

https://doi.org/10.24432/C59K5F

Dataset source: https://archive.ics.uci.edu/dataset/360/air