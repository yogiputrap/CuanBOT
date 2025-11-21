from typing import Dict, Optional


class WhatsAppAdapter:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
    
    def extract_message(self, webhook_data: Dict) -> tuple[str, str]:
        user_id = webhook_data.get("from", "unknown")
        user_text = webhook_data.get("text", {}).get("body", "")
        return user_id, user_text
    
    def process_webhook(self, webhook_data: Dict) -> Dict:
        user_id, user_text = self.extract_message(webhook_data)
        
        result = self.orchestrator.process_message(
            user_text=user_text,
            channel="whatsapp",
            user_id=user_id
        )
        
        return {
            "to": user_id,
            "type": "text",
            "text": {"body": result.get("assistant_view", "Maaf, terjadi kesalahan.")}
        }
    
    def send_message(self, to: str, message: str) -> bool:
        print(f"[WhatsApp] Sending to {to}: {message[:50]}...")
        return True
