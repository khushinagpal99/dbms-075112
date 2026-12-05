
import json
from datetime import date, timedelta
from pathlib import Path

# Create the data folder
DATA = Path("data")
DATA.mkdir(exist_ok=True)

# -------------------------
# 1. CUSTOMERS
# -------------------------

customers = [
    {"customer_id": 101, "name": "Aarav Sharma", "email": "aarav.sharma@example.com", "city": "Delhi", "age": 22},
    {"customer_id": 102, "name": "Ananya Gupta", "email": "ananya.gupta@example.com", "city": "Mumbai", "age": 25},
    {"customer_id": 103, "name": "Rohan Mehta", "email": "rohan.mehta@example.com", "city": "Delhi", "age": 28},
    {"customer_id": 104, "name": "Isha Verma", "email": "isha.verma@example.com", "city": "Bengaluru", "age": 31},
    {"customer_id": 105, "name": "Kabir Singh", "email": "kabir.singh@example.com", "city": "Pune", "age": 24},
    {"customer_id": 106, "name": "Meera Iyer", "email": "meera.iyer@example.com", "city": "Chennai", "age": 29},
    {"customer_id": 107, "name": "Arjun Nair", "email": "arjun.nair@example.com", "city": "Kochi", "age": 35},
    {"customer_id": 108, "name": "Sara Khan", "email": "sara.khan@example.com", "city": "Hyderabad", "age": 27},
    {"customer_id": 109, "name": "Dev Patel", "email": "dev.patel@example.com", "city": "Ahmedabad", "age": 23},
    {"customer_id": 110, "name": "Priya Das", "email": "priya.das@example.com", "city": "Kolkata", "age": 32},
    {"customer_id": 111, "name": "Vivaan Rao", "email": "vivaan.rao@example.com", "city": "Delhi", "age": 26},
    {"customer_id": 112, "name": "Aditi Joshi", "email": "aditi.joshi@example.com", "city": "Jaipur", "age": 30},
    {"customer_id": 113, "name": "Neil Thomas", "email": "neil.thomas@example.com", "city": "Mumbai", "age": 34},
    {"customer_id": 114, "name": "Tara Kapoor", "email": "tara.kapoor@example.com", "city": "Lucknow", "age": 21},
    {"customer_id": 115, "name": "Yash Malhotra", "email": "yash.malhotra@example.com", "city": "Chandigarh", "age": 38}
]

# -------------------------
# 2. PRODUCTS
# -------------------------

product_rows = [
    (201, "Wireless Mouse", "Electronics", 799, 50),
    (202, "Cotton T-Shirt", "Clothing", 599, 30),
    (203, "Headphones", "Electronics", 1499, 20),
    (204, "Water Bottle", "Home", 399, 75),
    (205, "Running Shoes", "Footwear", 2499, 18),
    (206, "Notebook Set", "Stationery", 249, 100),
    (207, "Bluetooth Speaker", "Electronics", 1899, 25),
    (208, "Denim Jeans", "Clothing", 1799, 22),
    (209, "Desk Lamp", "Home", 999, 35),
    (210, "Backpack", "Accessories", 1299, 28),
    (211, "Coffee Mug", "Home", 299, 60),
    (212, "Smart Watch", "Electronics", 3499, 15),
    (213, "Formal Shirt", "Clothing", 1199, 24),
    (214, "Yoga Mat", "Fitness", 899, 40),
    (215, "Sunglasses", "Accessories", 699, 32),
    (216, "Power Bank", "Electronics", 1599, 27),
    (217, "Watercolor Set", "Stationery", 499, 45),
    (218, "Casual Sandals", "Footwear", 1099, 20),
    (219, "Cushion Cover", "Home", 349, 55),
    (220, "Travel Pouch", "Accessories", 449, 48)
]

products = [
    {
        "product_id": pid,
        "product_name": name,
        "category": category,
        "price": price,
        "stock": stock
    }
    for pid, name, category, price, stock in product_rows
]

# -------------------------
# 3. ORDERS
# -------------------------

orders = []
statuses = ["Delivered", "Shipped", "Pending", "Cancelled"]

for i in range(30):

    order_id = 301 + i
    customer_id = 101 + ((i * 7) % 15)

    number_of_items = 1 + (i % 3)
    items = []

    for j in range(number_of_items):

        product = products[(i * 3 + j * 5) % 20]

        quantity = 1 + ((i + j) % 3)

        items.append({
            "product_id": product["product_id"],
            "quantity": quantity,
            "price": product["price"]
        })

    total = sum(
        item["quantity"] * item["price"]
        for item in items
    )

    order_date = date(2026, 10, 1) + timedelta(days=(i * 3) % 60)

    orders.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "order_date": {
            "$date": order_date.isoformat() + "T00:00:00Z"
        },
        "items": items,
        "total_amount": total,
        "status": statuses[i % 4]
    })

# -------------------------
# 4. SAVE JSON FILES
# -------------------------

datasets = {
    "customers.json": customers,
    "products.json": products,
    "orders.json": orders
}

for filename, records in datasets.items():

    with open(DATA / filename, "w", encoding="utf-8") as file:

        json.dump(records, file, indent=4)

    print(filename, "created:", len(records), "records")

print("Dataset generation completed.")
