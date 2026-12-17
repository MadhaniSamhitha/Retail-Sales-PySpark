
import csv
import random
from datetime import date, timedelta

random.seed(42)

products = {
    "Laptop": ("Electronics", 45000, 85000),
    "Mobile": ("Electronics", 12000, 55000),
    "Headphones": ("Electronics", 800, 5000),
    "Shirt": ("Clothing", 500, 2000),
    "Jeans": ("Clothing", 900, 3000),
    "Shoes": ("Footwear", 1200, 6000),
    "Rice": ("Groceries", 40, 100),
    "Oil": ("Groceries", 100, 250),
    "Chair": ("Furniture", 1500, 6000),
    "Table": ("Furniture", 2500, 10000)
}

cities = ["Hyderabad", "Bengaluru", "Chennai", "Mumbai",
          "Delhi", "Pune", "Kolkata", "Vijayawada"]

start_date = date(2025, 1, 1)

with open("data/retail_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "order_id", "order_date", "customer_id",
        "product", "category", "quantity",
        "unit_price", "city"
    ])

    for i in range(1, 5001):
        product = random.choice(list(products.keys()))
        category, min_price, max_price = products[product]

        order_date = start_date + timedelta(
            days=random.randint(0, 364)
        )

        writer.writerow([
            f"ORD{i:05d}",
            order_date,
            f"CUST{random.randint(1, 1000):04d}",
            product,
            category,
            random.randint(1, 5),
            random.randint(min_price, max_price),
            random.choice(cities)
        ])

print("Dataset created successfully!")
print("Total records: 5000")
