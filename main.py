
import os

from pyspark.sql import SparkSession

from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.data_analysis import analyze_data
from src.visualization import create_visualizations


def main():

    print("===================================")
    print(" RETAIL SALES DATA ANALYSIS SYSTEM")
    print("===================================")

    os.makedirs("output", exist_ok=True)

    # Initialize Spark
    spark = (
        SparkSession.builder
        .appName("RetailSalesAnalysis")
        .master("local[*]")
        .getOrCreate()
    )

    try:
        # Step 1: Load data
        df = load_data(spark, "data/retail_sales.csv")

        # Step 2: Clean data
        cleaned_df = clean_data(df)

        # Step 3: Save cleaned dataset
       # Step 3: Save cleaned dataset
        cleaned_df.toPandas().to_csv(
        "output/cleaned_data.csv",
        index=False
)

        # Step 4: Analyze data
        results = analyze_data(cleaned_df)

        # Step 5: Save analysis results
        for name in [
            "product_sales",
            "category_sales",
            "city_sales",
            "monthly_sales"
        ]:
            results[name].toPandas().to_csv(
                f"output/{name}.csv",
                index=False
            )

        # Step 6: Save business summary
        with open("output/summary.txt", "w") as file:
            file.write(
                f"Total Revenue: {results['total_revenue']}\n"
            )
            file.write(
                f"Total Orders: {results['total_orders']}\n"
            )
            file.write(
                f"Total Customers: {results['total_customers']}\n"
            )

        # Step 7: Generate charts
        create_visualizations(results)

        print("\n===================================")
        print(" PROJECT EXECUTED SUCCESSFULLY!")
        print("===================================")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
