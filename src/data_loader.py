
def load_data(spark, file_path):
    print("\nLoading retail sales dataset...")

    df = spark.read.csv(
        file_path,
        header=True,
        inferSchema=True
    )

    print("\nDataset loaded successfully!")

    print("\nDataset Structure:")
    df.printSchema()

    print("\nFirst Five Records:")
    df.show(5)

    print("Total Records:", df.count())

    return df
