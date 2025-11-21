# 📚 CuanBot v0.1 - API Documentation

## 🔌 Orchestrator API

### `process_message(user_text, channel, user_id)`

**Fungsi utama untuk memproses pesan dari user.**

#### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `user_text` | `str` | Yes | - | Pesan dari user |
| `channel` | `str` | No | `"streamlit"` | Sumber pesan: `streamlit`, `telegram`, `whatsapp` |
| `user_id` | `str` | No | `"user_001"` | ID unik user |

#### Returns

```python
{
    "assistant_view": str,      # Teks untuk ditampilkan ke user
    "payload": dict,            # BackendPayload (JSON)
    "status": str,              # "success" | "error" | "need_clarification"
    "transaction_id": int,      # (optional) ID transaksi yang disimpan
    "forecast": dict,           # (optional) Hasil prediksi
    "report": dict,             # (optional) Laporan bulanan
    "anomalies": dict           # (optional) Hasil deteksi anomali
}
```

#### Example

```python
from app.llm_client import GeminiClient
from app.app import Orchestrator

llm_client = GeminiClient(api_key="your_key")
orchestrator = Orchestrator(llm_client)

result = orchestrator.process_message(
    user_text="Beli plastik kemasan 120rb tunai",
    channel="streamlit",
    user_id="user_001"
)

print(result["assistant_view"])
```

---

## 🤖 LLM Client API

### `GeminiClient(api_key, timezone)`

**Client untuk Gemini API dengan template prompt khusus CuanBot.**

#### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `api_key` | `str` | Yes | - | Google Gemini API key |
| `timezone` | `str` | No | `"Asia/Jakarta"` | Timezone untuk parsing tanggal |

#### Methods

##### `generate(user_text, channel, user_id)`

Generate dual output dari Gemini.

**Returns:**
```python
DualOutput(
    assistant_view: str,
    backend_payload: BackendPayload
)
```

---

## 🗄️ Storage API

### `TransactionRepository(db_path)`

**Repository untuk menyimpan dan mengambil data transaksi.**

#### Methods

##### `save_transaction(transaction_data, user_id, channel)`

Simpan transaksi ke database.

**Parameters:**
- `transaction_data`: `dict` - Data transaksi (dari `BackendPayload.transaction`)
- `user_id`: `str` - ID user
- `channel`: `str` - Sumber channel

**Returns:** `int` - Transaction ID

##### `get_transactions(user_id, limit=100)`

Ambil transaksi user.

**Returns:** `List[dict]` - List transaksi

##### `get_monthly_summary(user_id, year, month)`

Ambil ringkasan bulanan.

**Returns:** 
```python
{
    "income": float,
    "expense": float,
    "income_count": int,
    "expense_count": int,
    "net": float,
    "categories": {
        "category_name": {
            "total": float,
            "count": int
        }
    }
}
```

---

## 🤖 Services API

### Classifier

```python
from app.services.classifier import nb_classifier

category, confidence = nb_classifier.get_category_confidence(transaction)
# Returns: ("operasional", 0.85)
```

### Forecaster

```python
from app.services.forecast import arima_forecaster

result = arima_forecaster.forecast(transactions, horizon_days=30)
# Returns: {
#   "success": True,
#   "total_forecast": 3150000,
#   "average_daily": 105000,
#   "forecast_values": [...]
# }
```

### Anomaly Detector

```python
from app.services.anomaly import anomaly_detector

result = anomaly_detector.detect(transactions, window_days=30)
# Returns: {
#   "success": True,
#   "anomalies_count": 2,
#   "anomalies": [...]
# }
```

---

## 📱 Channel Adapters

### Telegram Adapter

```python
from app.channels.telegram_adapter import TelegramAdapter

adapter = TelegramAdapter(bot_token, orchestrator)

# Setup handlers
adapter.setup_handlers()

# Run polling
adapter.run_polling()

# Setup webhook (async)
await adapter.setup_webhook("https://your-domain.com/webhook")
```

### WhatsApp Adapter

```python
from app.channels.whatsapp_adapter import WhatsAppAdapter

adapter = WhatsAppAdapter(orchestrator)

# Process webhook
response = adapter.process_webhook(webhook_data)
# Returns: {"to": user_id, "type": "text", "text": {"body": message}}
```

---

## 📊 Backend Payload Schema

### BackendPayload

```json
{
  "intent": "add_transaction|forecast|monthly_report|anomaly_explain|general_query",
  "confidence": 0.0-1.0,
  "channel": "streamlit|telegram|whatsapp",
  "transaction": {
    "type": "expense|income",
    "amount": {
      "value": 0,
      "currency": "IDR"
    },
    "date": "YYYY-MM-DD",
    "time": "HH:MM:SS",
    "description": "string",
    "counterparty": "string",
    "payment_method": "cash|transfer|e-wallet|kredit",
    "category": "auto|operasional|gaji|inventory|marketing|utilitas|lain-lain",
    "tags": ["tag1", "tag2"],
    "raw_text": "original message"
  },
  "analysis": {
    "need_classifier": true|false,
    "need_forecast": true|false,
    "need_anomaly_check": true|false,
    "forecast_horizon_days": 0,
    "insights_md": ""
  },
  "clarifications": ["question1", "question2"],
  "errors": ["error1", "error2"]
}
```

---

## 🔄 Integration Flow

### Streamlit Integration

```python
import streamlit as st
from app.llm_client import GeminiClient
from app.app import Orchestrator

llm_client = GeminiClient(api_key=st.secrets["GEMINI_API_KEY"])
orchestrator = Orchestrator(llm_client)

user_input = st.chat_input("Ketik pesan...")
if user_input:
    result = orchestrator.process_message(user_input, "streamlit", "user_001")
    st.write(result["assistant_view"])
```

### FastAPI Integration

```python
from fastapi import FastAPI, Request
from app.llm_client import GeminiClient
from app.app import Orchestrator

app = FastAPI()
llm_client = GeminiClient(api_key=os.getenv("GEMINI_API_KEY"))
orchestrator = Orchestrator(llm_client)

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    result = orchestrator.process_message(
        user_text=data["message"],
        channel=data.get("channel", "api"),
        user_id=data.get("user_id", "guest")
    )
    return result
```

### Flask Integration

```python
from flask import Flask, request, jsonify
from app.llm_client import GeminiClient
from app.app import Orchestrator

app = Flask(__name__)
llm_client = GeminiClient(api_key=os.getenv("GEMINI_API_KEY"))
orchestrator = Orchestrator(llm_client)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    result = orchestrator.process_message(
        user_text=data["message"],
        channel=data.get("channel", "api"),
        user_id=data.get("user_id", "guest")
    )
    return jsonify(result)
```

---

## 🔒 Authentication (Coming Soon)

Future versions akan include:
- JWT-based authentication
- API key management
- Rate limiting
- User role management

---

## 📝 Error Handling

### Common Errors

| Error Code | Description | Solution |
|------------|-------------|----------|
| `parse_error` | JSON parsing gagal | Cek format response LLM |
| `missing_api_key` | API key tidak ada | Set `GEMINI_API_KEY` di `.env` |
| `db_error` | Database error | Cek koneksi database |
| `intent_unknown` | Intent tidak dikenali | Update prompt template |

### Error Response Example

```python
{
    "assistant_view": "Maaf, terjadi kesalahan...",
    "payload": {
        "intent": "error",
        "confidence": 0.0,
        "channel": "streamlit",
        "errors": ["API key invalid"]
    },
    "status": "error"
}
```

---

## 🧪 Testing

### Unit Test Example

```python
import pytest
from app.llm_client import GeminiClient
from app.app import Orchestrator

def test_add_transaction():
    llm_client = GeminiClient(api_key="test_key")
    orchestrator = Orchestrator(llm_client)
    
    result = orchestrator.process_message(
        user_text="Beli plastik 100rb",
        channel="test",
        user_id="test_user"
    )
    
    assert result["status"] == "success"
    assert "transaction_id" in result
```

---

## 📖 Further Reading

- [Gemini API Documentation](https://ai.google.dev/docs)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Pydantic Documentation](https://docs.pydantic.dev)

---

**Last Updated:** 2025-01-21  
**Version:** 0.1
