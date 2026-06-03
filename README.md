# RevIQ — AI Revenue Analytics Platform

RevIQ is an intelligent business analytics platform that leverages AI to provide instant, data-driven insights into retail revenue operations. It analyzes Superstore sales data using the Groq API (powered by Llama 3.3) to generate executive summaries, detect anomalies, and answer business questions in real-time.

---

## 🎯 Features

- **AI-Powered Analysis**: Uses Groq's Llama 3.3 LLM to understand and analyze business data
- **Executive Reporting**: Auto-generates CFO-ready executive summaries
- **Anomaly Detection**: Identifies critical revenue anomalies with likely causes and recommendations
- **Interactive Q&A**: Web-based interface to ask business questions and get instant answers
- **KPI Dashboard**: Comprehensive key performance indicators summarized from Superstore data
- **Multi-Format Reports**: Generate reports in text, CSV, and summary formats

---

## 📁 Project Structure

```
RevIQ/
├── data/
│   └── Superstore.csv              # Sales data (2011-2014)
├── scripts/
│   ├── ai_analyst.py               # Core AI analysis engine
│   └── app.py                       # Flask web application
├── outputs/
│   ├── ai_report.txt               # Generated AI analysis report
│   ├── kpi_summary.txt             # KPI metrics summary
│   ├── category_summary.csv        # Sales by category breakdown
│   ├── region_summary.csv          # Sales by region breakdown
│   └── monthly_revenue.csv         # Monthly revenue trends
├── dashboards/                     # Dashboard visualizations (future)
├── notebools/
│   └── business_questions.md       # Analysis framework & business questions
├── .env                            # Environment variables (API keys)
└── README.md                       # This file
```

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- Groq API Key
- Virtual environment (recommended)

### 2. Setup

```bash
# Clone or navigate to the project
cd RevIQ

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install groq pandas python-dotenv flask
```

### 3. Configure API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

Get your API key from [console.groq.com](https://console.groq.com)

### 4. Run the AI Analyst

```bash
cd scripts
python ai_analyst.py
```

This generates:
- Executive summary
- Anomaly report
- Stakeholder narrative
- Saves to `../outputs/ai_report.txt`

### 5. Run the Web App

```bash
cd scripts
python app.py
```

Then open your browser to `http://localhost:5000`

---

## 📊 Components

### ai_analyst.py

The core analysis engine that processes Superstore data and generates insights.

**Key Functions:**

- `read_kpis()` - Reads CSV data and calculates key performance indicators
  - Total revenue, profit, and profit margin
  - Sales by category, region, and customer segment
  - Top 5 products by revenue
  - Date range analysis

- `ask_groq(system, user)` - Sends prompts to Groq Llama 3.3 LLM
  - Takes system instructions and user messages
  - Returns AI-generated analysis

- `exec_summary(data)` - Generates CFO executive summary
  - Headline performance metrics
  - Key drivers and opportunities
  - Risks and recommended actions

- `anomaly_report(data)` - Identifies critical anomalies
  - Top 3 anomalies with numbers
  - Likely causes
  - Recommended actions

- `stakeholder_narrative(data)` - Creates board-ready narratives
  - Positive framing with honest concerns
  - Non-technical language
  - 2-paragraph format

- `answer_question(data, question)` - Answers specific business questions
  - Context: full KPI dataset
  - Response: data-backed insights with specific numbers

### app.py

A Flask web application providing an interactive interface to RevIQ.

**Features:**

- **Homepage** (`/`) - Clean, minimal UI
- **Ask Endpoint** (`/POST /ask`) - Accepts JSON questions and returns AI answers
- **Real-time Processing** - Queries Groq API on demand
- **Responsive Design** - Works on desktop and mobile

**Usage:**

1. Enter a business question (e.g., "Which region is most profitable?")
2. Click "Ask"
3. Receive instant AI-powered answer with specific numbers and insights

---

## 📈 Data Source

**Dataset**: Superstore Sales (2011-2014)

**Dimensions**:
- **Time Period**: January 2011 - December 2014
- **Records**: ~10,000 transactions
- **Geography**: United States (50 states)
- **Customers**: ~2,500 unique customers

**Key Metrics**:
- **Sales**: Total revenue per transaction
- **Profit**: Net profit after costs
- **Discount**: Applied discount percentage
- **Quantity**: Units sold

**Categories**:
- Furniture
- Office Supplies
- Technology

**Customer Segments**:
- Consumer
- Corporate
- Home Office

**Regions**:
- South, West, Central, East

---

## 📋 Business Questions Covered

RevIQ can answer questions across multiple domains:

### Revenue & Sales
- "What is the total revenue by category?"
- "Which sub-categories generate the highest sales?"
- "How do sales trends evolve over time?"

### Profitability
- "What is the overall profit margin?"
- "Which products have negative profit?"
- "How does discount impact profit?"

### Customer Analysis
- "Which customer segment generates the most revenue?"
- "Who are our top 10 customers?"
- "What is the average order value by segment?"

### Regional Performance
- "Which region is most profitable?"
- "What is the sales growth by region?"
- "Regional market share analysis?"

### Operations
- "How does shipping mode affect delivery time?"
- "What is the optimal discount strategy?"
- "Order frequency analysis by region?"

See `notebools/business_questions.md` for the complete business questions framework.

---

## 📁 Output Files

The system generates several output files in the `outputs/` directory:

| File | Purpose | Format |
|------|---------|--------|
| `ai_report.txt` | Main AI analysis report | Text |
| `kpi_summary.txt` | Key performance indicators | Text |
| `category_summary.csv` | Sales breakdown by category | CSV |
| `region_summary.csv` | Sales breakdown by region | CSV |
| `monthly_revenue.csv` | Revenue trends by month | CSV |

---

## 🔧 Configuration

### Environment Variables (.env)

```env
GROQ_API_KEY=your_api_key_here
```

### Flask Settings (app.py)

```python
app.run(debug=True, port=5000)  # Change port if needed
```

---

## 📊 Workflow

```
Superstore.csv
      ↓
read_kpis() - Extract & Calculate KPIs
      ↓
KPI Data (summary statistics)
      ├─→ exec_summary() → Executive Summary
      ├─→ anomaly_report() → Anomaly Flags
      ├─→ stakeholder_narrative() → Board Narrative
      └─→ answer_question() → Custom Analysis
      ↓
Groq Llama 3.3 LLM (AI Processing)
      ↓
ai_report.txt (Combined Report)
```

---

## 🛠️ Troubleshooting

### Issue: UnicodeDecodeError when reading CSV
**Solution**: The CSV uses Latin-1 encoding. The code already handles this with:
```python
df = pd.read_csv(csv_path, encoding='latin-1')
```

### Issue: API Key not found
**Solution**: Ensure `.env` file exists in project root with valid `GROQ_API_KEY`

### Issue: Port 5000 already in use
**Solution**: Change port in `app.py`:
```python
app.run(port=5001)  # Use different port
```

### Issue: ModuleNotFoundError
**Solution**: Install missing packages:
```bash
pip install groq pandas python-dotenv flask
```

---

## 📚 Technologies Used

- **Python 3.8+**: Core language
- **Groq API**: Llama 3.3 LLM for AI analysis
- **Pandas**: Data manipulation and analysis
- **Flask**: Web framework for interactive app
- **Python-dotenv**: Environment variable management

---

## 🎓 Use Cases

1. **Executive Dashboards**: Automated reporting for leadership
2. **Business Intelligence**: Real-time Q&A on sales data
3. **Anomaly Detection**: Identify operational issues
4. **Sales Analysis**: Understand revenue drivers
5. **Regional Performance**: Compare branch performance
6. **Customer Insights**: Segment and analyze customer value

---

## 📝 Future Enhancements

- [ ] Interactive dashboards with charts and graphs
- [ ] Multi-dataset support (expand beyond Superstore)
- [ ] Predictive forecasting (ML models)
- [ ] Custom report scheduling
- [ ] Email delivery of reports
- [ ] Advanced drill-down analysis
- [ ] API endpoint for third-party integration

---

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review `notebools/business_questions.md` for analysis framework
3. Examine `outputs/` directory for generated reports

---

## 📄 License

This project is provided as-is for analytical and educational purposes.

---

## 🙏 Credits

- **Data Source**: Superstore Sales Dataset
- **AI Engine**: Groq Llama 3.3
- **Framework**: Flask + Pandas

---

**Last Updated**: May 31, 2026  
**Version**: 1.0
