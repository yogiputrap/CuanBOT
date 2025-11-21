from typing import Optional
from app.schemas import TransactionData


class NBClassifier:
    def __init__(self):
        self.categories = {
            "operasional": ["plastik", "kemasan", "bahan", "material", "supplies"],
            "gaji": ["gaji", "upah", "honor", "salary"],
            "inventory": ["stok", "barang", "inventory", "persediaan"],
            "marketing": ["iklan", "promosi", "ads", "marketing", "social media"],
            "utilitas": ["listrik", "air", "internet", "telepon", "sewa"],
            "lain-lain": []
        }
    
    def classify(self, transaction: TransactionData) -> str:
        if transaction.category != "auto":
            return transaction.category
        
        text = f"{transaction.description} {' '.join(transaction.tags)}".lower()
        
        for category, keywords in self.categories.items():
            for keyword in keywords:
                if keyword in text:
                    return category
        
        return "lain-lain"
    
    def get_category_confidence(self, transaction: TransactionData) -> tuple[str, float]:
        category = self.classify(transaction)
        
        text = f"{transaction.description} {' '.join(transaction.tags)}".lower()
        confidence = 0.5
        
        for keyword in self.categories.get(category, []):
            if keyword in text:
                confidence = min(0.95, confidence + 0.2)
        
        return category, confidence


nb_classifier = NBClassifier()
