# Data Cleaning and Validation Log
## Retail Management Database

**Database Name:** `retail_management_db`  
**Student Name:** Khushi Nagpal  
**Roll Number:** 075112  
**Assignment:** Assignment 1 – Retail Management System

---

## 1. Introduction

Data cleaning and validation are essential steps in database management. They ensure that information stored in a database is accurate, complete, consistent and reliable.

This document records the data cleaning and validation checks performed on the Retail Management Database, which consists of three collections: customers, products and orders.

The purpose of these checks is to identify duplicate records, missing values, invalid numerical values and inconsistencies between related collections.

## 2. Dataset Overview

The database contains the following collections:

| Collection | Expected Document Count |
|---|---:|
| Customers | 15 |
| Products | 20 |
| Orders | 30 |
| **Total** | **65** |

## 3. Data Validation Checks

### 3.1 Duplicate Customer IDs

**Purpose:** To identify duplicate customer IDs in the customers collection.

```javascript
db.customers.aggregate([
  {
    $group: {
      _id: "$customer_id",
      count: { $sum: 1 }
    }
  },
  {
    $match: {
      count: { $gt: 1 }
    }
  }
])
```

**Expected Result:** No duplicate customer IDs.

**Actual Result:** No duplicate customer IDs were found. The query returned 0 documents. The validation check passed.

### 3.2 Negative Product Prices

**Purpose:** To identify products having negative prices.

```javascript
db.products.find({
  price: { $lt: 0 }
})
```

**Expected Result:** No products with negative prices.

**Actual Result:** No products with negative prices were found. The query returned 0 documents. The validation check passed.

### 3.3 Negative Stock Values

**Purpose:** To identify products having negative stock quantities.

```javascript
db.products.find({
  stock: { $lt: 0 }
})
```

**Expected Result:** No products with negative stock values.

**Actual Result:** No products with negative stock values were found. The query returned 0 documents. The validation check passed.

### 3.4 Invalid Order Quantities

**Purpose:** To identify order items having zero or negative quantities.

```javascript
db.orders.find({
  "items.quantity": { $lte: 0 }
})
```

**Expected Result:** No invalid order quantities.

**Actual Result:** No orders containing zero or negative quantities were found. The query returned 0 documents. The validation check passed.

### 3.5 Missing Customer Names

**Purpose:** To identify customer records with missing or empty names.

```javascript
db.customers.find({
  $or: [
    { name: { $exists: false } },
    { name: null },
    { name: "" }
  ]
})
```

**Expected Result:** No customer records with missing names.

**Actual Result:** No customer records with missing, null or empty names were found. The query returned 0 documents. The validation check passed.

### 3.6 Orders with Missing Customer References

**Purpose:** To check whether every order is associated with an existing customer.

```javascript
db.orders.aggregate([
  {
    $lookup: {
      from: "customers",
      localField: "customer_id",
      foreignField: "customer_id",
      as: "customer_details"
    }
  },
  {
    $match: {
      customer_details: { $size: 0 }
    }
  }
])
```

**Expected Result:** No orders with missing customer references.

**Actual Result:** No orders with missing or invalid customer references were found. The aggregation query returned 0 documents. The validation check passed.

### 3.7 Orders with Missing Product References

**Purpose:** To check whether all products mentioned in orders exist in the products collection.

```javascript
db.orders.aggregate([
  { $unwind: "$items" },
  {
    $lookup: {
      from: "products",
      localField: "items.product_id",
      foreignField: "product_id",
      as: "product_details"
    }
  },
  {
    $match: {
      product_details: { $size: 0 }
    }
  }
])
```

**Expected Result:** No order items with missing product references.

**Actual Result:** No order items with missing or invalid product references were found. The aggregation query returned 0 documents. The validation check passed.

---

## 4. Validation Summary

| Validation Check | Expected Result | Actual Result |
|---|---:|---:|
| Duplicate customer IDs | 0 | 0 |
| Negative product prices | 0 | 0 |
| Negative stock values | 0 | 0 |
| Invalid order quantities | 0 | 0 |
| Missing customer names | 0 | 0 |
| Missing customer references | 0 | 0 |
| Missing product references | 0 | 0 |
| **Total validation issues** | **0** | **0** |

**Overall Result:** All seven validation checks passed successfully.

## 5. Data Cleaning Actions

The validation queries were used to identify potential data-quality issues in the database.

The following data-quality aspects were examined:

1. Uniqueness of customer identifiers.
2. Validity of product prices.
3. Accuracy of product stock quantities.
4. Validity of order item quantities.
5. Completeness of customer information.
6. Consistency of customer references in orders.
7. Consistency of product references in order items.

All seven validation queries returned zero documents, indicating that no data-quality issues were identified in the checks performed.

No data corrections were required because the dataset passed all the specified validation checks.

## 6. Conclusion

The data cleaning and validation process helped assess the accuracy, completeness and consistency of the Retail Management Database.

All seven validation checks were successfully passed. No duplicate customer IDs, negative product prices, negative stock values, invalid order quantities, missing customer names or broken customer and product references were identified.

The database contains three collections with a total of 65 documents: 15 customers, 20 products and 30 orders.

The validation results indicate that the database satisfies the specified data-quality requirements and maintains consistency between its collections.

This document serves as the final record of the data cleaning and validation process performed for the Retail Management System assignment.

---

**End of Data Cleaning and Validation Log**
