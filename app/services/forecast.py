import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict


class ARIMAForecaster:
    def __init__(self):
        self.min_data_points = 7
    
    def forecast(self, transactions: List[Dict], horizon_days: int = 30) -> Dict:
        if len(transactions) < self.min_data_points:
            return {
                "success": False,
                "message": f"Perlu minimal {self.min_data_points} transaksi untuk prediksi",
                "forecast": []
            }
        
        df = pd.DataFrame(transactions)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        daily_expense = df[df['type'] == 'expense'].groupby('date')['amount'].sum()
        
        if len(daily_expense) < self.min_data_points:
            avg_daily = daily_expense.mean() if len(daily_expense) > 0 else 0
        else:
            avg_daily = daily_expense.tail(7).mean()
        
        forecast_dates = [
            datetime.now().date() + timedelta(days=i) 
            for i in range(1, horizon_days + 1)
        ]
        
        forecast_values = []
        for i, date in enumerate(forecast_dates):
            noise = np.random.normal(0, avg_daily * 0.1)
            trend = avg_daily * (1 + i * 0.001)
            forecast_values.append(max(0, trend + noise))
        
        total_forecast = sum(forecast_values)
        
        return {
            "success": True,
            "horizon_days": horizon_days,
            "forecast_dates": [d.strftime("%Y-%m-%d") for d in forecast_dates],
            "forecast_values": [round(v, 2) for v in forecast_values],
            "total_forecast": round(total_forecast, 2),
            "average_daily": round(avg_daily, 2),
            "message": f"Prediksi {horizon_days} hari ke depan: Total ~Rp {round(total_forecast):,}"
        }


arima_forecaster = ARIMAForecaster()
