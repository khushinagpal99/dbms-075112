// 1. Display all customers
db.customers.find()

// 2. Find customers from Delhi
db.customers.find({ city: "Delhi" })

// 3. Display selected customer details
db.customers.find(
  {},
  { _id: 0, customer_id: 1, name: 1, email: 1, city: 1 }
)

// 4. Sort products by price (highest first)
db.products.find().sort({ price: -1 })

// 5. Find products costing more than 700
db.products.find({ price: { $gt: 700 } })

// 6. Count all orders
db.orders.countDocuments({})

// 7. Find delivered orders
db.orders.find({ status: "Delivered" })

// 8. Connect orders with customers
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

// 9. Connect orders with products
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