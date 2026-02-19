# Pre-Delinquency Risk Calculator

## Overview

This system detects early signs of financial stress in retail banking customers 2-4 weeks before they miss a loan payment. It analyzes transaction patterns, calculates risk scores, and recommends proactive interventions.

## Features

- Synthetic customer transaction data generation
- 8 financial stress indicators (salary delay, balance decline, failed payments, etc.)
- Risk scoring algorithm (0-100 scale)
- Three-tier risk classification (High/Medium/Low)
- Automated intervention recommendations
- Portfolio-level risk analytics

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
```bash
# Install required libraries
pip install -r requirements.txt
```

## Usage

### Run the system
```bash
python risk_calculator.py
```

### Expected Output
The script will:
1. Generate synthetic data for 30 customers
2. Calculate risk scores based on financial stress signals
3. Display top 10 highest-risk customers with detailed analysis
4. Show portfolio-level risk summary statistics
5. Save full report to `risk_report.csv`

### Sample Output
```
Customer: C001
  Salary Delay: 7 days
  Balance Change: -30.5%
  Failed Payments: 3
  Utility Delay: 8 days
  Credit Utilization: 89%
  → RISK SCORE: 85/100 (HIGH RISK)
  → ACTION: Contact customer immediately via relationship manager...

PORTFOLIO RISK SUMMARY
Total Customers Analyzed: 30
High Risk: 8 customers (26.7%)
Medium Risk: 10 customers (33.3%)
Low Risk: 12 customers (40.0%)
```

## Risk Indicators

The system monitors 8 key financial stress signals:
- **Salary Delay** - Days late compared to expected credit date
- **Balance Decline** - Week-over-week savings account percentage drop
- **Failed Payments** - Count of failed auto-debit attempts
- **Utility Delay** - Days late on utility bill payments
- **Credit Utilization** - Outstanding balance vs credit limit ratio
- **ATM Withdrawals** - Increase compared to 3-month baseline
- **Lending App Activity** - Frequency of UPI transactions to lending apps
- **Discretionary Spending** - Change in dining/entertainment/leisure spend

## Risk Categories

- **HIGH RISK (70-100)**: Immediate intervention required - offer restructuring
- **MEDIUM RISK (40-69)**: Proactive outreach - send wellness tips and support options
- **LOW RISK (0-39)**: Monitor only - no immediate action needed

## Technical Details

- **Language**: Python 3.8+
- **Core Libraries**: pandas, numpy
- **Data Volume**: Optimized for 30-10,000 customer records
- **Execution Time**: < 10 seconds for 30 customers

## Project Structure
```
.
├── risk_calculator.py    # Main script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── risk_report.csv      # Generated output (created after first run)
```

## Future Enhancements

This prototype demonstrates core logic. Production version would include:
- Real-time streaming data integration (Kafka/Kinesis)
- XGBoost/LightGBM machine learning models
- SHAP explainability for model predictions
- REST API for banking system integration
- Interactive Streamlit dashboard
- Automated retraining pipeline

