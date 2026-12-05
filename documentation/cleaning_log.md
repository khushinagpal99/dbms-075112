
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

**Actual Result:** Pending execution of validation query.

### 3.2 Negative Product Prices

**Purpose:** To identify products having negative prices.

```javascript
db.products.find({
  price: { $lt: 0 }
})
```

**Expected Result:** No products with negative prices.

**Actual Result:** Pending execution of validation query.

### 3.3 Negative Stock Values

**Purpose:** To identify products having negative stock quantities.

```javascript
db.products.find({
  stock: { $lt: 0 }
})
```

**Expected Result:** No products with negative stock values.

**Actual Result:** Pending execution of validation query.

### 3.4 Invalid Order Quantities

**Purpose:** To identify order items having zero or negative quantities.

```javascript
db.orders.find({
  "items.quantity": { $lte: 0 }
})
```

**Expected Result:** No invalid order quantities.

**Actual Result:** Pending execution of validation query.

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

**Actual Result:** Pending execution of validation query.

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

**Actual Result:** Pending execution of validation query.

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

**Actual Result:** Pending execution of validation query.

---

## 4. Validation Summary

| Validation Check | Expected Result | Actual Result |
|---|---|---|
| Duplicate customer IDs | 0 | Pending |
| Negative product prices | 0 | Pending |
| Negative stock values | 0 | Pending |
| Invalid order quantities | 0 | Pending |
| Missing customer names | 0 | Pending |
| Missing customer references | 0 | Pending |
| Missing product references | 0 | Pending |

## 5. Data Cleaning Actions

The validation queries are used to identify potential data-quality issues in the database.

The following data-quality aspects are examined:

1. Uniqueness of customer identifiers.
2. Validity of product prices.
3. Accuracy of product stock quantities.
4. Validity of order item quantities.
5. Completeness of customer information.
6. Consistency of customer references in orders.
7. Consistency of product references in order items.

Any records identified as invalid will be examined before corrections are made.

If errors are found, the original values and corrected values will be documented.

No data corrections are claimed unless they have actually been performed.

## 6. Conclusion

Data cleaning and validation help maintain the accuracy, completeness and consistency of the Retail Management Database.

The seven validation checks documented above examine duplicate identifiers, negative values, invalid quantities, missing information and broken relationships between collections.

The database contains three collections with an expected total of 65 documents.

The results obtained from executing these validation queries will help determine whether the database meets the required data-quality standards.

This document serves as a record of the validation process performed for the Retail Management System assignment.

---

**End of Data Cleaning and Validation Log**
