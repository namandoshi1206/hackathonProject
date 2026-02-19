import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

def generate_synthetic_data(num_customers=30):
    customers = []
    
    for i in range(num_customers):
        customer_id = f"C{str(i+1).zfill(3)}"
        is_distressed = random.random() < 0.3
        
        if is_distressed:
            salary_delay_days = random.randint(3, 15)
            balance_change_pct = random.uniform(-40, -10)
            failed_payments = random.randint(1, 4)
            utility_delay_days = random.randint(2, 12)
            atm_withdrawal_increase = random.uniform(1.5, 3.0)
            credit_utilization = random.uniform(0.75, 0.98)
            lending_app_txns = random.randint(3, 12)
            discretionary_spending_change = random.uniform(-60, -20)
        else:
            salary_delay_days = random.randint(0, 2)
            balance_change_pct = random.uniform(-5, 15)
            failed_payments = random.randint(0, 1)
            utility_delay_days = random.randint(0, 3)
            atm_withdrawal_increase = random.uniform(0.8, 1.2)
            credit_utilization = random.uniform(0.1, 0.6)
            lending_app_txns = random.randint(0, 2)
            discretionary_spending_change = random.uniform(-10, 20)
        
        customers.append({
            'customer_id': customer_id,
            'salary_delay_days': salary_delay_days,
            'balance_change_pct': balance_change_pct,
            'failed_payments': failed_payments,
            'utility_delay_days': utility_delay_days,
            'atm_withdrawal_increase': atm_withdrawal_increase,
            'credit_utilization': credit_utilization,
            'lending_app_txns': lending_app_txns,
            'discretionary_spending_change': discretionary_spending_change
        })
    
    return pd.DataFrame(customers)

def calculate_risk_score(row):
    score = 0
    
    if row['salary_delay_days'] > 10:
        score += 20
    elif row['salary_delay_days'] > 5:
        score += 15
    elif row['salary_delay_days'] > 2:
        score += 10
    elif row['salary_delay_days'] > 0:
        score += 5
    
    if row['balance_change_pct'] < -30:
        score += 20
    elif row['balance_change_pct'] < -20:
        score += 15
    elif row['balance_change_pct'] < -10:
        score += 10
    elif row['balance_change_pct'] < 0:
        score += 5
    
    score += min(row['failed_payments'] * 7, 20)
    
    if row['utility_delay_days'] > 8:
        score += 15
    elif row['utility_delay_days'] > 5:
        score += 10
    elif row['utility_delay_days'] > 2:
        score += 5
    
    if row['credit_utilization'] > 0.9:
        score += 15
    elif row['credit_utilization'] > 0.75:
        score += 10
    elif row['credit_utilization'] > 0.6:
        score += 5
    
    if row['atm_withdrawal_increase'] > 2.0:
        score += 5
    elif row['atm_withdrawal_increase'] > 1.5:
        score += 3
    
    if row['lending_app_txns'] > 5:
        score += 5
    elif row['lending_app_txns'] > 2:
        score += 3
    
    return min(score, 100)

def get_risk_category(score):
    if score >= 70:
        return "HIGH RISK"
    elif score >= 40:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"

def get_intervention_recommendation(score, category):
    if category == "HIGH RISK":
        return "Contact customer immediately via relationship manager. Offer payment holiday, loan restructuring, or emergency credit facility."
    elif category == "MEDIUM RISK":
        return "Send proactive SMS/app notification with financial wellness tips and support options."
    else:
        return "Monitor only - no immediate action required."

def print_customer_report(row):
    print(f"\nCustomer: {row['customer_id']}")
    print(f"  Salary Delay: {row['salary_delay_days']} days")
    print(f"  Balance Change: {row['balance_change_pct']:.1f}%")
    print(f"  Failed Payments: {row['failed_payments']}")
    print(f"  Utility Delay: {row['utility_delay_days']} days")
    print(f"  Credit Utilization: {row['credit_utilization']:.0%}")
    print(f"  → RISK SCORE: {row['risk_score']}/100 ({row['risk_category']})")
    print(f"  → ACTION: {row['intervention']}")

def print_summary(df):
    print("\n" + "="*80)
    print("PORTFOLIO RISK SUMMARY")
    print("="*80)
    
    high_risk = len(df[df['risk_category'] == 'HIGH RISK'])
    medium_risk = len(df[df['risk_category'] == 'MEDIUM RISK'])
    low_risk = len(df[df['risk_category'] == 'LOW RISK'])
    
    print(f"\nTotal Customers Analyzed: {len(df)}")
    print(f"High Risk: {high_risk} customers ({high_risk/len(df)*100:.1f}%)")
    print(f"Medium Risk: {medium_risk} customers ({medium_risk/len(df)*100:.1f}%)")
    print(f"Low Risk: {low_risk} customers ({low_risk/len(df)*100:.1f}%)")
    
    print(f"\nAverage Risk Score: {df['risk_score'].mean():.1f}")
    print(f"Customers Requiring Immediate Action: {high_risk}")
    print(f"Estimated Prevented Defaults (70% success rate): {int(high_risk * 0.7)}")

def main():
    print("="*80)
    print("PRE-DELINQUENCY INTERVENTION ENGINE")
    print("Early Financial Stress Detection System")
    print("Barclays Hackathon 2025")
    print("="*80)
    
    print("\n[1/4] Generating synthetic customer data...")
    df = generate_synthetic_data(num_customers=30)
    print(f"✓ Generated data for {len(df)} customers")
    
    print("\n[2/4] Calculating risk scores...")
    df['risk_score'] = df.apply(calculate_risk_score, axis=1)
    df['risk_category'] = df['risk_score'].apply(get_risk_category)
    print("✓ Risk scores calculated")
    
    print("\n[3/4] Generating intervention recommendations...")
    df['intervention'] = df.apply(
        lambda row: get_intervention_recommendation(row['risk_score'], row['risk_category']), 
        axis=1
    )
    print("✓ Recommendations generated")
    
    print("\n[4/4] Displaying results...")
    print("\n" + "="*80)
    print("INDIVIDUAL CUSTOMER RISK REPORTS")
    print("="*80)
    
    df_sorted = df.sort_values('risk_score', ascending=False)
    
    print("\n>>> TOP 10 HIGHEST RISK CUSTOMERS <<<")
    for _, row in df_sorted.head(10).iterrows():
        print_customer_report(row)
    
    print_summary(df)
    
    output_file = 'risk_report.csv'
    df_sorted.to_csv(output_file, index=False)
    print(f"\n✓ Full report saved to: {output_file}")
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()
