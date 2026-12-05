# Data Dictionary
## Retail Management Database

**Database Name:** `retail_management_db`  
**Student Name:** Khushi Nagpal  
**Roll Number:** 075112

## 1. Introduction

A data dictionary provides a description of the fields used in a database. It explains what each field represents and helps users understand the structure of the stored information.

The Retail Management Database contains three collections: customers, products and orders.

## 2. Customers Collection

The customers collection stores information about individuals who purchase products from the retail business.

| Field Name | Data Type | Description |
|---|---|---|
| `_id` | ObjectId | MongoDB-generated unique document identifier |
| `customer_id` | Number | Unique customer identification number |
| `name` | String | Full name of the customer |
| `email` | String | Customer's email address |
| `city` | String | City where the customer is located |
| `age` | Number | Age of the customer |

**Purpose:** This collection helps the business maintain customer information and identify customers associated with orders.

## 3. Products Collection

The products collection stores details about products available for sale.

| Field Name | Data Type | Description |
|---|---|---|
| `_id` | ObjectId | MongoDB-generated unique document identifier |
| `product_id` | Number | Unique product identification number |
| `product_name` | String | Name of the product |
| `category` | String | Category to which the product belongs |
| `price` | Number | Selling price of the product |
| `stock` | Number | Available quantity of the product |

**Purpose:** This collection helps the business manage its product catalogue, prices and stock availability.

## 4. Orders Collection

The orders collection stores information about customer purchases.

| Field Name | Data Type | Description |
|---|---|---|
| `_id` | ObjectId | MongoDB-generated unique document identifier |
| `order_id` | Number | Unique order identification number |
| `customer_id` | Number | Identifies the customer who placed the order |
| `order_date` | Date | Date on which the order was placed |
| `items` | Array | Contains details of products included in the order |
| `total_amount` | Number | Total value of the order |
| `status` | String | Current status of the order |

### 4.1 Fields inside the items array

Each order can contain one or more purchased items.

| Field Name | Data Type | Description |
|---|---|---|
| `product_id` | Number | Identifies the purchased product |
| `quantity` | Number | Number of units purchased |
| `price` | Number | Price per unit recorded in the order |

## 5. Summary of Collections

| Collection | Main identifier | Purpose |
|---|---|---|
| Customers | customer_id | Stores customer information |
| Products | product_id | Stores product information |
| Orders | order_id | Stores purchase information |

## 6. Conclusion

The data dictionary explains the structure and purpose of each field in the Retail Management Database. It helps users understand the information stored in each collection and how the collections support retail operations.