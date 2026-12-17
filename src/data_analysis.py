
from pyspark.sql.functions import (
    sum,
    countDistinct,
    month,
    year
)

def analyze_data(df):
    print("\nStarting Sales Analysis...")

    # Overall business metrics
    total_revenue = df.agg(
        sum("revenue")
    ).first()[0]

    total_orders = df.select(
        countDistinct("order_id")
    ).first()[0]

    total_customers = df.select(
        countDistinct("customer_id")
    ).first()[0]

    # Product-wise sales
    product_sales = df.groupBy("product").agg(
        sum("revenue").alias("total_sales")
    ).orderBy("total_sales", ascending=False)

    # Category-wise sales
    category_sales = df.groupBy("category").agg(
        sum("revenue").alias("total_sales")
    ).orderBy("total_sales", ascending=False)

    # City-wise sales
    city_sales = df.groupBy("city").agg(
        sum("revenue").alias("total_sales")
    ).orderBy("total_sales", ascending=False)

    # Monthly sales trends
    monthly_sales = df.groupBy(
        year("order_date").alias("year"),
        month("order_date").alias("month")
    ).agg(
        sum("revenue").alias("total_sales")
    ).orderBy("year", "month")

    # Display business insights
    print("\nTotal Revenue:", total_revenue)
    print("Total Orders:", total_orders)
    print("Total Customers:", total_customers)

    print("\nProduct-wise Sales:")
    product_sales.show()

    print("\nCategory-wise Sales:")
    category_sales.show()

    print("\nCity-wise Sales:")
    city_sales.show()

    print("\nMonthly Sales:")
    monthly_sales.show()

    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "product_sales": product_sales,
        "category_sales": category_sales,
        "city_sales": city_sales,
        "monthly_sales": monthly_sales
    }
