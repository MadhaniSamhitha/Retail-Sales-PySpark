
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import os


def create_visualizations(results):

    output = "output"
    os.makedirs(output, exist_ok=True)

    # 1. Product-wise Sales Chart
    product = results["product_sales"].toPandas()

    plt.figure(figsize=(9, 5))
    plt.bar(product["product"], product["total_sales"])
    plt.title("Product-wise Sales")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(output + "/product_sales.png")
    plt.close()

    # 2. Category-wise Sales Chart
    category = results["category_sales"].toPandas()

    plt.figure(figsize=(7, 7))
    plt.pie(
        category["total_sales"],
        labels=category["category"],
        autopct="%1.1f%%"
    )
    plt.title("Category-wise Sales")
    plt.savefig(output + "/category_sales.png")
    plt.close()

    # 3. City-wise Sales Chart
    city = results["city_sales"].toPandas()

    plt.figure(figsize=(9, 5))
    plt.bar(city["city"], city["total_sales"])
    plt.title("City-wise Sales")
    plt.xlabel("City")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output + "/city_sales.png")
    plt.close()

    # 4. Monthly Sales Trend
    monthly = results["monthly_sales"].toPandas()

    monthly["period"] = (
        monthly["year"].astype(str)
        + "-"
        + monthly["month"].astype(str).str.zfill(2)
    )

    plt.figure(figsize=(9, 5))
    plt.plot(
        monthly["period"],
        monthly["total_sales"],
        marker="o"
    )
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(output + "/monthly_sales.png")
    plt.close()

    print("\nAll charts generated successfully!")
