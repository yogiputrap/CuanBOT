import sqlite3
import json
from typing import List, Dict, Optional
from datetime import datetime
import os


class TransactionRepository:
    def __init__(self, db_path: str = "./cuanbot.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                channel TEXT NOT NULL,
                type TEXT NOT NULL,
                amount_value REAL NOT NULL,
                amount_currency TEXT DEFAULT 'IDR',
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                description TEXT,
                counterparty TEXT,
                payment_method TEXT,
                category TEXT,
                tags TEXT,
                raw_text TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                analysis_type TEXT NOT NULL,
                result TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        
        conn.commit()
        conn.close()
    
    def save_transaction(self, transaction_data: Dict, user_id: str, channel: str) -> int:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        tags_json = json.dumps(transaction_data.get('tags', []))
        
        cursor.execute("""
            INSERT INTO transactions (
                user_id, channel, type, amount_value, amount_currency,
                date, time, description, counterparty, payment_method,
                category, tags, raw_text, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            channel,
            transaction_data['type'],
            transaction_data['amount']['value'],
            transaction_data['amount'].get('currency', 'IDR'),
            transaction_data['date'],
            transaction_data['time'],
            transaction_data['description'],
            transaction_data.get('counterparty', ''),
            transaction_data.get('payment_method', ''),
            transaction_data.get('category', 'auto'),
            tags_json,
            transaction_data.get('raw_text', ''),
            now,
            now
        ))
        
        transaction_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return transaction_id
    
    def get_transactions(self, user_id: str, limit: int = 100) -> List[Dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, user_id, channel, type, amount_value, amount_currency,
                   date, time, description, counterparty, payment_method,
                   category, tags, raw_text, created_at
            FROM transactions
            WHERE user_id = ?
            ORDER BY date DESC, time DESC
            LIMIT ?
        """, (user_id, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        transactions = []
        for row in rows:
            transactions.append({
                'id': row[0],
                'user_id': row[1],
                'channel': row[2],
                'type': row[3],
                'amount': {'value': row[4], 'currency': row[5]},
                'date': row[6],
                'time': row[7],
                'description': row[8],
                'counterparty': row[9],
                'payment_method': row[10],
                'category': row[11],
                'tags': json.loads(row[12]) if row[12] else [],
                'raw_text': row[13],
                'created_at': row[14]
            })
        
        return transactions
    
    def get_monthly_summary(self, user_id: str, year: int, month: int) -> Dict:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        date_pattern = f"{year}-{month:02d}-%"
        
        cursor.execute("""
            SELECT type, SUM(amount_value), COUNT(*)
            FROM transactions
            WHERE user_id = ? AND date LIKE ?
            GROUP BY type
        """, (user_id, date_pattern))
        
        rows = cursor.fetchall()
        
        cursor.execute("""
            SELECT category, SUM(amount_value), COUNT(*)
            FROM transactions
            WHERE user_id = ? AND date LIKE ? AND type = 'expense'
            GROUP BY category
        """, (user_id, date_pattern))
        
        category_rows = cursor.fetchall()
        conn.close()
        
        summary = {
            'income': 0,
            'expense': 0,
            'income_count': 0,
            'expense_count': 0,
            'net': 0,
            'categories': {}
        }
        
        for row in rows:
            if row[0] == 'income':
                summary['income'] = row[1]
                summary['income_count'] = row[2]
            elif row[0] == 'expense':
                summary['expense'] = row[1]
                summary['expense_count'] = row[2]
        
        summary['net'] = summary['income'] - summary['expense']
        
        for row in category_rows:
            summary['categories'][row[0]] = {
                'total': row[1],
                'count': row[2]
            }
        
        return summary
    
    def save_analysis(self, user_id: str, analysis_type: str, result: Dict) -> int:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        result_json = json.dumps(result)
        
        cursor.execute("""
            INSERT INTO analyses (user_id, analysis_type, result, created_at)
            VALUES (?, ?, ?, ?)
        """, (user_id, analysis_type, result_json, now))
        
        analysis_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return analysis_id


transaction_repo = TransactionRepository()
