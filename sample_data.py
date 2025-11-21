import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from app.storage.repo import transaction_repo

load_dotenv()


def generate_sample_transactions(user_id: str = "sample_user", count: int = 20):
    print(f"🔧 Generating {count} sample transactions for user: {user_id}")
    
    base_date = datetime.now() - timedelta(days=30)
    
    sample_data = [
        {
            "type": "expense",
            "amount": {"value": 120000, "currency": "IDR"},
            "description": "Plastik kemasan",
            "category": "operasional",
            "payment_method": "cash",
            "tags": ["kemasan", "supplies"]
        },
        {
            "type": "expense",
            "amount": {"value": 250000, "currency": "IDR"},
            "description": "Gaji karyawan part-time",
            "category": "gaji",
            "payment_method": "transfer",
            "tags": ["salary"]
        },
        {
            "type": "income",
            "amount": {"value": 500000, "currency": "IDR"},
            "description": "Penjualan ke Toko A",
            "category": "auto",
            "payment_method": "transfer",
            "tags": ["sales", "toko-a"]
        },
        {
            "type": "expense",
            "amount": {"value": 75000, "currency": "IDR"},
            "description": "Listrik bulan ini",
            "category": "utilitas",
            "payment_method": "transfer",
            "tags": ["utility", "electricity"]
        },
        {
            "type": "expense",
            "amount": {"value": 150000, "currency": "IDR"},
            "description": "Beli bahan baku",
            "category": "inventory",
            "payment_method": "cash",
            "tags": ["inventory", "raw-material"]
        },
        {
            "type": "income",
            "amount": {"value": 750000, "currency": "IDR"},
            "description": "Pembayaran dari customer B",
            "category": "auto",
            "payment_method": "e-wallet",
            "tags": ["sales", "customer-b"]
        },
        {
            "type": "expense",
            "amount": {"value": 200000, "currency": "IDR"},
            "description": "Iklan Facebook Ads",
            "category": "marketing",
            "payment_method": "kredit",
            "tags": ["advertising", "facebook"]
        },
        {
            "type": "expense",
            "amount": {"value": 50000, "currency": "IDR"},
            "description": "Internet cafe",
            "category": "utilitas",
            "payment_method": "cash",
            "tags": ["utility", "internet"]
        },
        {
            "type": "income",
            "amount": {"value": 300000, "currency": "IDR"},
            "description": "Jual produk online",
            "category": "auto",
            "payment_method": "e-wallet",
            "tags": ["online-sales"]
        },
        {
            "type": "expense",
            "amount": {"value": 85000, "currency": "IDR"},
            "description": "Bensin motor",
            "category": "operasional",
            "payment_method": "cash",
            "tags": ["fuel", "transportation"]
        },
    ]
    
    transactions_created = []
    
    for i in range(count):
        sample = sample_data[i % len(sample_data)].copy()
        
        transaction_date = base_date + timedelta(days=i)
        sample["date"] = transaction_date.strftime("%Y-%m-%d")
        sample["time"] = f"{9 + (i % 10)}:00:00"
        sample["raw_text"] = f"Sample transaction: {sample['description']}"
        sample["counterparty"] = ""
        
        transaction_id = transaction_repo.save_transaction(
            sample, user_id, "sample"
        )
        
        transactions_created.append(transaction_id)
        print(f"  ✅ Created transaction #{transaction_id}: {sample['description']}")
    
    print(f"\n✅ Successfully created {len(transactions_created)} transactions!")
    return transactions_created


def show_summary(user_id: str = "sample_user"):
    print(f"\n📊 Summary for user: {user_id}")
    print("=" * 60)
    
    transactions = transaction_repo.get_transactions(user_id, limit=100)
    print(f"Total Transactions: {len(transactions)}")
    
    total_income = sum(t['amount']['value'] for t in transactions if t['type'] == 'income')
    total_expense = sum(t['amount']['value'] for t in transactions if t['type'] == 'expense')
    
    print(f"💰 Total Income: Rp {total_income:,.0f}")
    print(f"💸 Total Expense: Rp {total_expense:,.0f}")
    print(f"📈 Net: Rp {(total_income - total_expense):,.0f}")
    
    categories = {}
    for t in transactions:
        if t['type'] == 'expense':
            cat = t.get('category', 'unknown')
            categories[cat] = categories.get(cat, 0) + t['amount']['value']
    
    print(f"\n📊 Expense by Category:")
    for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {cat}: Rp {amount:,.0f}")
    
    print("=" * 60)


def main():
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "clear":
        print("🗑️  Clearing database...")
        if os.path.exists("cuanbot.db"):
            os.remove("cuanbot.db")
            print("✅ Database cleared")
        else:
            print("⚠️  No database found")
        return
    
    user_id = sys.argv[1] if len(sys.argv) > 1 else "sample_user"
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    
    generate_sample_transactions(user_id, count)
    show_summary(user_id)


if __name__ == "__main__":
    main()
