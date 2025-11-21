import pandas as pd
import numpy as np
from typing import List, Dict
from datetime import datetime, timedelta


class AnomalyDetector:
    def __init__(self):
        self.threshold_multiplier = 2.5
    
    def detect(self, transactions: List[Dict], window_days: int = 30) -> Dict:
        if len(transactions) < 5:
            return {
                "success": False,
                "message": "Perlu minimal 5 transaksi untuk deteksi anomali",
                "anomalies": []
            }
        
        df = pd.DataFrame(transactions)
        df['date'] = pd.to_datetime(df['date'])
        df['amount_value'] = df['amount'].apply(lambda x: x['value'] if isinstance(x, dict) else x)
        
        cutoff_date = datetime.now() - timedelta(days=window_days)
        df_window = df[df['date'] >= cutoff_date]
        
        if len(df_window) < 3:
            return {
                "success": False,
                "message": f"Tidak cukup transaksi dalam {window_days} hari terakhir",
                "anomalies": []
            }
        
        mean_amount = df_window['amount_value'].mean()
        std_amount = df_window['amount_value'].std()
        
        threshold = mean_amount + (self.threshold_multiplier * std_amount)
        
        anomalies = []
        for idx, row in df_window.iterrows():
            if row['amount_value'] > threshold:
                anomalies.append({
                    "date": row['date'].strftime("%Y-%m-%d"),
                    "amount": row['amount_value'],
                    "description": row.get('description', 'N/A'),
                    "category": row.get('category', 'N/A'),
                    "deviation_pct": round(((row['amount_value'] - mean_amount) / mean_amount) * 100, 2)
                })
        
        return {
            "success": True,
            "window_days": window_days,
            "mean_amount": round(mean_amount, 2),
            "std_amount": round(std_amount, 2),
            "threshold": round(threshold, 2),
            "anomalies_count": len(anomalies),
            "anomalies": anomalies,
            "message": f"Ditemukan {len(anomalies)} transaksi tidak biasa dalam {window_days} hari terakhir"
        }


anomaly_detector = AnomalyDetector()
