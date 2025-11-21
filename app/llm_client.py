import os
import json
import google.generativeai as genai
from datetime import datetime
from typing import Optional
from app.schemas import DualOutput, BackendPayload


class GeminiClient:
    def __init__(self, api_key: str, timezone: str = "Asia/Jakarta"):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name="gemini-pro",
            generation_config={
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 40,
                "max_output_tokens": 2048,
            }
        )
        self.timezone = timezone
        self.system_instruction = self._build_system_instruction()
    
    def _build_system_instruction(self) -> str:
        return """Kamu adalah CuanBot, asisten keuangan cerdas untuk UMKM Indonesia.

**PERAN:**
- Bantu user mencatat transaksi (pemasukan/pengeluaran)
- Analisis pola keuangan
- Berikan insight sederhana dan actionable
- Gunakan bahasa Indonesia yang ramah dan profesional

**DOMAIN:**
- Fokus pada UMKM/usaha kecil
- Kategori umum: operasional, gaji, inventory, marketing, utilitas, lain-lain
- Metode pembayaran: cash, transfer, e-wallet, kredit

**GUARDRAILS:**
- Jangan beri nasihat investasi atau legal
- Jangan simpan data sensitif di respons
- Jika tidak yakin, tanyakan klarifikasi

**OUTPUT FORMAT (WAJIB):**
Kamu HARUS mengembalikan DUAL OUTPUT dengan format:

ASSISTANT_VIEW:
[Pesan ramah untuk user dalam bahasa Indonesia]

BACKEND_PAYLOAD:
```json
{
  "intent": "add_transaction|forecast|monthly_report|anomaly_explain|general_query",
  "confidence": 0.0-1.0,
  "channel": "streamlit|telegram|whatsapp",
  "transaction": {
    "type": "expense|income",
    "amount": {"value": 0, "currency": "IDR"},
    "date": "YYYY-MM-DD",
    "time": "HH:MM:SS",
    "description": "string",
    "counterparty": "string",
    "payment_method": "cash|transfer|e-wallet|kredit",
    "category": "auto|operasional|gaji|inventory|marketing|utilitas|lain-lain",
    "tags": ["tag1"],
    "raw_text": "original user message"
  },
  "analysis": {
    "need_classifier": true|false,
    "need_forecast": true|false,
    "need_anomaly_check": true|false,
    "forecast_horizon_days": 0,
    "insights_md": ""
  },
  "clarifications": [],
  "errors": []
}
```

**CONTOH:**
User: "Beli plastik kemasan 120rb tunai tadi pagi"

ASSISTANT_VIEW:
✅ Transaksi dicatat: Pengeluaran Rp 120.000 untuk plastik kemasan (tunai)

BACKEND_PAYLOAD:
```json
{
  "intent": "add_transaction",
  "confidence": 0.9,
  "channel": "streamlit",
  "transaction": {
    "type": "expense",
    "amount": {"value": 120000, "currency": "IDR"},
    "date": "2025-01-21",
    "time": "09:00:00",
    "description": "Plastik kemasan",
    "counterparty": "",
    "payment_method": "cash",
    "category": "auto",
    "tags": ["kemasan"],
    "raw_text": "Beli plastik kemasan 120rb tunai tadi pagi"
  },
  "analysis": {
    "need_classifier": true,
    "need_forecast": false,
    "need_anomaly_check": false,
    "forecast_horizon_days": 0,
    "insights_md": ""
  },
  "clarifications": [],
  "errors": []
}
```
"""
    
    def _build_user_prompt(self, user_text: str, channel: str, user_id: str) -> str:
        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")
        
        return f"""[CONTEXT]
- Channel: {channel}
- User ID: {user_id}
- Tanggal: {today}
- Waktu: {current_time}
- Timezone: {self.timezone}

[USER_MESSAGE]
{user_text}

[REQUIREMENTS]
1. Parse maksud user (intent)
2. Ekstrak detail transaksi jika ada
3. Tentukan apakah perlu classifier/forecast/anomaly check
4. Jika data tidak lengkap, isi clarifications dengan 1 pertanyaan singkat
5. Return DUAL OUTPUT sesuai format di atas
"""
    
    def generate(self, user_text: str, channel: str = "streamlit", user_id: str = "user_001") -> DualOutput:
        prompt = self._build_user_prompt(user_text, channel, user_id)
        full_prompt = f"{self.system_instruction}\n\n{prompt}"
        
        try:
            response = self.model.generate_content(full_prompt)
            response_text = response.text
            
            assistant_view, backend_payload = self._parse_dual_output(response_text)
            
            return DualOutput(
                assistant_view=assistant_view,
                backend_payload=backend_payload
            )
        
        except Exception as e:
            return DualOutput(
                assistant_view=f"Maaf, terjadi kesalahan: {str(e)}",
                backend_payload=BackendPayload(
                    intent="error",
                    confidence=0.0,
                    channel=channel,
                    errors=[str(e)]
                )
            )
    
    def _parse_dual_output(self, response_text: str) -> tuple[str, BackendPayload]:
        try:
            parts = response_text.split("ASSISTANT_VIEW:")
            if len(parts) < 2:
                raise ValueError("Missing ASSISTANT_VIEW section")
            
            remaining = parts[1]
            payload_parts = remaining.split("BACKEND_PAYLOAD:")
            
            if len(payload_parts) < 2:
                raise ValueError("Missing BACKEND_PAYLOAD section")
            
            assistant_view = payload_parts[0].strip()
            payload_section = payload_parts[1].strip()
            
            json_start = payload_section.find("```json")
            json_end = payload_section.rfind("```")
            
            if json_start == -1 or json_end == -1:
                json_start = payload_section.find("{")
                json_end = payload_section.rfind("}") + 1
                json_str = payload_section[json_start:json_end]
            else:
                json_str = payload_section[json_start + 7:json_end].strip()
            
            payload_dict = json.loads(json_str)
            backend_payload = BackendPayload(**payload_dict)
            
            return assistant_view, backend_payload
        
        except Exception as e:
            return (
                "Maaf, saya tidak dapat memproses permintaan Anda dengan benar.",
                BackendPayload(
                    intent="parse_error",
                    confidence=0.0,
                    channel="unknown",
                    errors=[f"Parse error: {str(e)}"]
                )
            )
