# Assignment 1 – Retail Management System

## 1. Project Overview

The Retail Management System is a database management project developed using **MongoDB**. The project focuses on organising and managing retail business information through a structured NoSQL database.

The system maintains information related to customers, products, and orders. It demonstrates the practical implementation of MongoDB database operations, document management, aggregation, and data validation.

## 2. Business Problem

Retail businesses handle large amounts of information related to customers, products, inventory, and orders. Managing this information without a properly organised database can result in data duplication, missing information, inconsistent records, and difficulties in retrieving accurate business information.

This project addresses these challenges by implementing a MongoDB-based Retail Management System that provides an organised approach to storing, managing, retrieving, and validating retail data.

## 3. Project Objectives

- Design and implement a retail management database using MongoDB.
- Create and manage collections for customers, products, and orders.
- Insert and manage documents within the database.
- Perform CRUD operations.
- Execute queries to retrieve and analyse information.
- Apply aggregation pipelines for data analysis.
- Identify and validate data quality issues.
- Maintain proper project documentation and execution evidence.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Database | MongoDB |
| Database Interface | MongoDB Compass |
| Query Language | MongoDB Query API / MongoDB Shell |
| Documentation | Markdown |
| Version Control | GitHub |

## 5. Database Details

**Database Name:** `retail_management_db`

The database consists of three primary collections:

| Collection | Expected Records | Purpose |
|---|---:|---|
| customers | 15 | Stores customer information. |
| products | 20 | Stores product details, pricing, and stock information. |
| orders | 30 | Stores order information and associated customer and product details. |

## 6. Database Operations

The project demonstrates the following MongoDB functionalities:

- Database and collection creation.
- Document insertion and retrieval.
- Document updates and deletion.
- Filtering and sorting.
- Projection of selected fields.
- Counting and aggregation.
- `$match`, `$group`, `$sort`, and `$lookup` operations.
- Data validation and integrity checks.

## 7. Data Cleaning and Validation

Data quality checks were performed to examine the accuracy, completeness, and consistency of the database.

The validation process included:

- Checking for duplicate customer identifiers.
- Identifying missing customer names.
- Checking for negative product prices.
- Checking for negative stock values.
- Identifying invalid order item quantities.
- Verifying customer references in orders.
- Verifying product references in orders.

The actual validation findings and results are documented in the Cleaning and Validation Log.

## 8. Repository Structure

```text
Assignment 1/
│
├── data/
│   ├── README.md
│   └── Dataset files
│
├── queries/
│   ├── README.md
│   └── MongoDB query files
│
├── documentation/
│   ├── README.md
│   ├── Dataset_Description.md
│   ├── Data_Dictionary.md
│   └── Cleaning_Validation_Log.md
│
├── output/
│   ├── README.md
│   └── Screenshots and query results
│
└── README.md
```

*Note: This structure represents the intended organisation of the Assignment 1 files.*

## 9. Project Outcomes

The project demonstrates the practical application of MongoDB in managing retail business information.

The key outcomes include:

- Successful creation of the retail management database.
- Organisation of customer, product, and order information into separate collections.
- Implementation of MongoDB CRUD operations.
- Execution of queries and aggregation pipelines.
- Identification and validation of data quality issues.
- Documentation of database operations and validation results.

## 10. Conclusion

This assignment provided practical experience in designing and implementing a NoSQL database using MongoDB. It strengthened the understanding of database creation, collection management, document operations, aggregation pipelines, and data validation.

The Retail Management System demonstrates how MongoDB can be used to organise retail information efficiently while maintaining data consistency and supporting meaningful data retrieval.

---

## Student Details

| Particulars | Details |
|---|---|
| Student Name | Khushi Nagpal |
| Roll Number | 075112 |
| Subject | Database Management Systems (DBMS) |
| Assignment | Assignment 1 |
| Project Title | Retail Management System |
| Database Technology | MongoDB |
