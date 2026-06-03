from groq import Groq
import os
from dotenv import load_dotenv

# Build absolute path to .env — works from any location
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dotenv_path = os.path.join(BASE, '.env')
load_dotenv(dotenv_path)

api_key = os.getenv("GROQ_API_KEY")
print(f"Looking for .env at: {dotenv_path}")
print(f"Key found: {api_key[:8] if api_key else 'NOT FOUND'}")

client = Groq(api_key=api_key)


def ask_groq(system, user):        # keep the same function name — nothing else needs to change
    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user}
        ]
    )
    return chat.choices[0].message.content

def exec_summary(data):
    return ask_groq(
        "You are RevIQ, a senior business analyst AI. Write concise, professional BI reports. Use specific numbers.",
        f"Write a 3-paragraph CFO executive summary.\nPara 1: headline performance.\nPara 2: key drivers and opportunities.\nPara 3: risks and recommended actions.\n\nDATA:\n{data}"
    )

def anomaly_report(data):
    return ask_groq(
        "You are a BA specialising in anomaly detection in retail revenue data.",
        f"Identify the 3 most important anomalies. For each: state it with numbers, likely cause, recommended action.\n\nDATA:\n{data}"
    )

def stakeholder_narrative(data):
    return ask_groq(
        "You write board-ready business narratives for non-technical stakeholders.",
        f"Write 2 short paragraphs for a board slide. Positive framing, honest about concerns. No jargon.\n\nDATA:\n{data}"
    )

def answer_question(data, question):
    return ask_groq(
        "You are RevIQ, an AI business analyst. Answer questions using data. Always reference specific numbers.",
        f"Answer this question:\n\nQuestion: {question}\n\nDATA:\n{data}"
    )

def read_kpis():
    """Read and summarize KPI data from Superstore.csv"""
    import pandas as pd
    
    csv_path = os.path.join(BASE, 'data', 'Superstore.csv')
    df = pd.read_csv(csv_path, encoding='latin-1')
    
    # Calculate key metrics
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    total_orders = df['Order ID'].nunique()
    total_customers = df['Customer ID'].nunique()
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    avg_discount = df['Discount'].mean() * 100
    
    # Sales by category
    sales_by_category = df.groupby('Category')['Sales'].sum().to_dict()
    profit_by_category = df.groupby('Category')['Profit'].sum().to_dict()
    
    # Sales by region
    sales_by_region = df.groupby('Region')['Sales'].sum().to_dict()
    profit_by_region = df.groupby('Region')['Profit'].sum().to_dict()
    
    # Customer segments
    sales_by_segment = df.groupby('Segment')['Sales'].sum().to_dict()
    
    # Top products
    top_products = df.groupby('Product Name')['Sales'].sum().nlargest(5).to_dict()
    
    # Date range
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d-%m-%Y')
    date_range = f"{df['Order Date'].min().strftime('%B %Y')} to {df['Order Date'].max().strftime('%B %Y')}"
    
    kpi_summary = f"""
SUPERSTORE KPI SUMMARY
======================

OVERALL METRICS:
- Total Revenue: ${total_sales:,.2f}
- Total Profit: ${total_profit:,.2f}
- Profit Margin: {profit_margin:.1f}%
- Total Orders: {total_orders:,}
- Unique Customers: {total_customers:,}
- Average Order Value: ${avg_order_value:,.2f}
- Average Discount Rate: {avg_discount:.1f}%
- Data Period: {date_range}

SALES BY CATEGORY:
{chr(10).join([f"- {cat}: ${sales:,.2f}" for cat, sales in sales_by_category.items()])}

PROFIT BY CATEGORY:
{chr(10).join([f"- {cat}: ${profit:,.2f}" for cat, profit in profit_by_category.items()])}

SALES BY REGION:
{chr(10).join([f"- {region}: ${sales:,.2f}" for region, sales in sales_by_region.items()])}

PROFIT BY REGION:
{chr(10).join([f"- {region}: ${profit:,.2f}" for region, profit in profit_by_region.items()])}

SALES BY CUSTOMER SEGMENT:
{chr(10).join([f"- {segment}: ${sales:,.2f}" for segment, sales in sales_by_segment.items()])}

TOP 5 PRODUCTS BY REVENUE:
{chr(10).join([f"- {prod}: ${sales:,.2f}" for prod, sales in top_products.items()])}
"""
    return kpi_summary

if __name__ == "__main__":
    print("Reading KPI data...")
    data = read_kpis()

    print("Generating executive summary...")
    s = exec_summary(data)
    print("Generating anomaly report...")
    a = anomaly_report(data)
    print("Generating stakeholder narrative...")
    n = stakeholder_narrative(data)

    report = f"""REVIQ AI ANALYST REPORT
========================

EXECUTIVE SUMMARY
-----------------
{s}

ANOMALY FLAGS
-------------
{a}

STAKEHOLDER NARRATIVE
---------------------
{n}
"""
    output_path = os.path.join(BASE, 'outputs', 'ai_report.txt')
    with open(output_path, 'w') as f:
        f.write(report)

    print("\nSaved to outputs/ai_report.txt")
    print("\nPreview:\n", s[:300])
