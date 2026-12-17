
from pyspark.sql.functions import col, to_date

def clean_data(df):
    print("\nStarting data cleaning...")

    # Remove duplicate records
    df = df.dropDuplicates()

    # Convert order_date into date format
    df = df.withColumn(
        "order_date",
        to_date(col("order_date"), "yyyy-MM-dd")
    )

    # Remove records with missing important values
    df = df.dropna(subset=[
        "order_id",
        "order_date",
        "customer_id",
        "product",
        "category",
        "quantity",
        "unit_price",
        "city"
    ])

    # Remove invalid quantity and price values
    df = df.filter(
        (col("quantity") > 0) &
        (col("unit_price") > 0)
    )

    # Calculate revenue
    df = df.withColumn(
        "revenue",
        col("quantity") * col("unit_price")
    )

    print("\nData cleaning completed!")
    print("Cleaned Records:", df.count())

    return df
