# Relationship Model
## Retail Management Database

**Database Name:** `retail_management_db`  
**Student Name:** Khushi Nagpal  
**Roll Number:** 075112

## 1. Introduction

A relationship model explains how different collections in a database are connected. In the Retail Management Database, three collections are used: customers, products and orders.

Although MongoDB is a NoSQL database, collections can be connected using common identification fields.

## 2. Collections and Their Roles

### 2.1 Customers

The customers collection stores customer details such as customer ID, name, email, city and age.

The `customer_id` field identifies each customer.

### 2.2 Products

The products collection stores product details such as product ID, product name, category, price and stock.

The `product_id` field identifies each product.

### 2.3 Orders

The orders collection stores purchase information. It contains an `order_id`, a `customer_id`, an order date, an array of purchased items, the total amount and the order status.

Each order refers to a customer through `customer_id`.

Each item in the `items` array refers to a product through `product_id`.

## 3. Relationship Explanation

### 3.1 Customers and Orders

The relationship between customers and orders is one-to-many.

- One customer can place multiple orders.
- Each order belongs to one customer.
- The `customer_id` field connects the two collections.

### 3.2 Orders and Products

An order can contain multiple products, and a product can appear in multiple orders.

- One order can contain several purchased items.
- Each purchased item refers to a product using `product_id`.
- The product details are stored separately in the products collection.

This creates a many-to-many business relationship between orders and products, represented through the embedded `items` array in each order document.

## 4. Conceptual Relationship Diagram

```text
CUSTOMERS
---------
customer_id
name
email
city
age
    |
    | One customer can place many orders
    |
    v
ORDERS
------
order_id
customer_id
order_date
items[]
total_amount
status
    |
    | Each item refers to a product
    |
    v
PRODUCTS
--------
product_id
product_name
category
price
stock
```

## 5. Embedded and Referenced Data

MongoDB supports two common ways of representing related information: embedding and referencing.

### 5.1 Embedded Data

In this database, the `items` array is embedded inside each order document.

This means product purchase details such as product ID, quantity and price are stored directly within the order.

**Advantage:** The purchased items can be retrieved together with the order without first querying a separate order-items collection.

### 5.2 Referenced Data

The orders collection uses `customer_id` to refer to a customer in the customers collection.

It also uses `product_id` within each item to refer to a product in the products collection.

**Advantage:** Customer and product details are maintained separately, reducing the need to repeat their complete information in every order.

## 6. MongoDB `$lookup` Operation

The `$lookup` operator is used to combine documents from two collections.

### Connecting Orders with Customers

```javascript
db.orders.aggregate([
  {
    $lookup: {
      from: "customers",
      localField: "customer_id",
      foreignField: "customer_id",
      as: "customer_details"
    }
  }
])
```

This operation matches the customer ID in an order with the corresponding customer ID in the customers collection.

### Connecting Orders with Products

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
  }
])
```

This operation first separates the embedded items into individual records and then matches their product IDs with the products collection.

## 7. Conclusion

The Retail Management Database demonstrates how MongoDB collections can be connected using references and embedded documents.

The customers and products collections store their information separately, while the orders collection connects them through identification fields. The `$lookup` operation allows related information to be retrieved from different collections.

This structure provides a practical example of managing relationships in a document-oriented database.