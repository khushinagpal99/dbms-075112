# DBMS Individual Assignment 1
## Retail Management Database Using MongoDB

**Student Name:** Khushi Nagpal  
**Roll Number:** 075112  
**Database Name:** `retail_management_db`  
**Technology Used:** MongoDB and MongoDB Compass

---

## 1. Introduction

Database Management Systems (DBMS) are used to store, organise, retrieve and manage information efficiently. Businesses generate large amounts of information through customers, products, sales and orders. A well-designed database helps organisations manage this information and make better business decisions.

For this assignment, a Retail Management Database has been developed using MongoDB. MongoDB is a NoSQL database that stores information in flexible, JSON-like documents called BSON documents.

The database represents a retail business and contains three collections: customers, products and orders.

## 2. Objectives

The main objectives of this assignment are:

- To create a database using MongoDB.
- To generate and store a sample retail dataset.
- To understand collections and documents in MongoDB.
- To perform data retrieval, filtering, sorting and counting operations.
- To understand relationships between collections.
- To use MongoDB aggregation and the `$lookup` operator.
- To perform basic data validation checks.

## 3. Dataset Description

A sample retail dataset was generated using Python and stored in JSON files before being imported into MongoDB Compass.

The database contains 65 documents across three collections.

| Collection | Number of documents | Description |
|---|---:|---|
| Customers | 15 | Customer details |
| Products | 20 | Product details |
| Orders | 30 | Customer purchase records |
| **Total** | **65** | **Complete dataset** |

### 3.1 Customers Collection

The customers collection stores information about customers, including their customer ID, name, email address, city and age.

### 3.2 Products Collection

The products collection stores product information such as product ID, product name, category, price and available stock.

### 3.3 Orders Collection

The orders collection stores order details, including order ID, customer ID, order date, purchased items, total amount and order status.

The `items` field contains an array of purchased products. Each item stores its product ID, quantity and price.

## 4. Database Structure

The database is named `retail_management_db`.

It contains the following collections:

- `customers`
- `products`
- `orders`

The database uses a combination of embedded and referenced information. Customer and product information is stored in separate collections. Orders refer to customers through `customer_id` and products through `product_id`. Purchased item details are embedded in the order document.

## 5. MongoDB Operations Performed

The following operations demonstrate how information can be retrieved and managed using MongoDB.

### 5.1 Display all customers

```javascript
db.customers.find()
```

This command retrieves all documents from the customers collection.

### 5.2 Find customers from Delhi

```javascript
db.customers.find({ city: "Delhi" })
```

This query filters customers based on their city.

### 5.3 Display selected customer information

```javascript
db.customers.find(
  {},
  { _id: 0, customer_id: 1, name: 1, email: 1, city: 1 }
)
```

This query demonstrates projection by displaying only selected fields.

### 5.4 Sort products by price

```javascript
db.products.find().sort({ price: -1 })
```

This command displays products in descending order of price.

### 5.5 Find products costing more than 700

```javascript
db.products.find({ price: { $gt: 700 } })
```

The `$gt` operator selects products whose price is greater than 700.

### 5.6 Count total orders

```javascript
db.orders.countDocuments({})
```

This command returns the total number of order documents.

### 5.7 Find delivered orders

```javascript
db.orders.find({ status: "Delivered" })
```

This query retrieves orders with Delivered status.

## 6. Relationships Between Collections

The database uses references to connect related information.

A customer can place multiple orders. The `customer_id` field in the orders collection connects each order to its customer.

An order can contain multiple products. Each item in the order's `items` array contains a `product_id` that identifies the corresponding product in the products collection.

MongoDB's `$lookup` operator is used to combine related documents from different collections.

## 7. Data Validation

Data validation is important to maintain accuracy and consistency.

The following checks are included in the project:

- Checking for duplicate customer IDs.
- Checking for negative product prices.
- Checking for negative stock values.
- Checking for invalid order quantities.
- Checking whether customer references exist.
- Checking whether product references exist.
- Checking whether order totals match the sum of item quantities multiplied by their prices.

The actual results of these checks are recorded separately in `cleaning_log.md`.

## 8. Business Relevance

A retail management database helps businesses maintain organised information about customers, products and orders.

For example, a retailer can use customer information to understand where customers are located, product information to monitor stock and pricing, and order information to monitor sales activity.

The database can also help identify popular products, track order statuses and connect purchases to individual customers.

## 9. Conclusion

This assignment provided practical experience in creating and managing a NoSQL database using MongoDB.

A retail management database was created with three collections: customers, products and orders. A sample dataset was generated using Python and imported into MongoDB Compass.

Different MongoDB operations were performed to retrieve, filter, sort and count records. The `$lookup` operator was also used to understand relationships between collections.

Overall, the assignment helped develop an understanding of MongoDB, document-oriented databases, database relationships and data validation.

---

**Note:** Query outputs and validation findings should be supported by screenshots saved in the project's `outputs` folder.