from fastapi import FastAPI
import pandas as pd
from sklearn.ensemble import IsolationForest

app = FastAPI(title="Retail BI & Anomaly Detection API")

@app.get("/analyze")
def analyze_pos_data():
    df = pd.read_csv("pos_sales_data.csv")
    
    # Feature engineering for anomaly detection
    features = df[["transactions", "gross_revenue", "net_margin_pct"]]
    
    model = IsolationForest(contamination=0.03, random_state=42)
    df["anomaly_score"] = model.fit_predict(features)
    
    anomalies = df[df["anomaly_score"] == -1].copy()
    
    # Summary KPIs for the latest day in the dataset
    latest_date = df["date"].max()
    latest_df = df[df["date"] == latest_date]
    
    summary = {
        "latest_date": latest_date,
        "total_revenue": round(float(latest_df["gross_revenue"].sum()), 2),
        "avg_margin_pct": round(float(latest_df["net_margin_pct"].mean()), 2),
        "anomaly_count": int(len(anomalies)),
        "flagged_records": anomalies.drop(columns=["anomaly_score"]).to_dict(orient="records")
    }
    return summary