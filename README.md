
# Retail Sales Data Analysis Using Python and PySpark

## Student Details
- **Student Name:** Madhani Samhitha
- **Roll Number:** 23211A6695

## Project Description
This project analyzes retail sales data using Python and Apache PySpark. It performs data loading, cleaning, transformation, and analysis to identify useful business insights.

The project analyzes total revenue, orders, customers, product-wise sales, category-wise sales, city-wise sales, and monthly sales trends. It also generates charts to present the results visually.

The project uses a synthetic dataset containing 5,000 retail sales records.

## Technologies Used
- Python 3.11
- Apache PySpark 3.5.3
- Pandas
- Matplotlib
- Java JDK 17
- Visual Studio Code

## Project Structure

```text
Retail-Sales-PySpark/
│
├── data/
│   └── retail_sales.csv
│
├── output/
│   ├── cleaned_data.csv
│   ├── product_sales.csv
│   ├── category_sales.csv
│   ├── city_sales.csv
│   ├── monthly_sales.csv
│   ├── summary.txt
│   └── generated charts
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   └── visualization.py
│
├── generate_data.py
├── main.py
├── requirements.txt
└── README.md

```

## Steps to Execute

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd Retail-Sales-PySpark
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:
```powershell
venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Generate the Dataset
```bash
python generate_data.py
```

### 6. Run the Project
```bash
python main.py
```

## Key Business Insights
- Identifies total retail revenue and order volume.
- Finds the highest-revenue products and categories.
- Compares sales performance across cities.
- Analyzes monthly revenue trends.
- Generates visual reports for business decision-making.

## Output
The project generates cleaned sales data, analysis reports, a business summary, and visualizations in the output folder.
