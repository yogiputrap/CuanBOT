# 🏗️ CuanBot v0.1 - Architecture

## System Overview

```
┌────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                         │
├────────────────────────────────────────────────────────────────┤
│  📱 Streamlit UI    │  📱 Telegram Bot    │  📱 WhatsApp (stub) │
└──────────┬──────────┴──────────┬──────────┴──────────┬──────────┘
           │                     │                     │
           └─────────────────────┼─────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────┐
│                      ORCHESTRATOR LAYER                        │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │  Orchestrator (app/app.py)                             │   │
│  │  • Parse user message                                  │   │
│  │  • Call LLM                                            │   │
│  │  • Execute decision matrix                             │   │
│  │  • Coordinate services                                 │   │
│  └────────────────────────────────────────────────────────┘   │
└───────────────────────────────┬───────────────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────┐
│                        LLM LAYER                               │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │  Gemini Client (app/llm_client.py)                     │   │
│  │  • Build prompt with context                           │   │
│  │  • Call Google Gemini API                              │   │
│  │  • Parse dual output                                   │   │
│  │  • Return assistant_view + backend_payload             │   │
│  └────────────────────────────────────────────────────────┘   │
└───────────────────────────────┬───────────────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────┐
│                       SERVICE LAYER                            │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐           │
│  │ Classifier  │  │ Forecaster  │  │  Anomaly    │           │
│  │   (NB)      │  │   (ARIMA)   │  │  Detector   │           │
│  │             │  │             │  │             │           │
│  │ • Categorize│  │ • Predict   │  │ • Detect    │           │
│  │   trans-    │  │   expenses  │  │   unusual   │           │
│  │   actions   │  │   30-90 days│  │   patterns  │           │
│  └─────────────┘  └─────────────┘  └─────────────┘           │
└───────────────────────────────┬───────────────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────┐
│                        DATA LAYER                              │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │  Transaction Repository (app/storage/repo.py)          │   │
│  │                                                         │   │
│  │  ┌──────────────┐         ┌──────────────┐            │   │
│  │  │ transactions │         │  analyses    │            │   │
│  │  │              │         │              │            │   │
│  │  │ • user_id    │         │ • user_id    │            │   │
│  │  │ • type       │         │ • type       │            │   │
│  │  │ • amount     │         │ • result     │            │   │
│  │  │ • date       │         │ • created_at │            │   │
│  │  │ • category   │         │              │            │   │
│  │  └──────────────┘         └──────────────┘            │   │
│  │                                                         │   │
│  │                 SQLite Database                         │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
```

---

## Component Interactions

### 1. User Message Flow

```
User Input (Text)
    ↓
Channel Adapter (Streamlit/Telegram)
    ↓
Orchestrator.process_message()
    ↓
LLM Client.generate()
    ↓ [API Call]
Google Gemini API
    ↓ [Response]
Parse Dual Output
    ├─ assistant_view (for user)
    └─ backend_payload (for system)
```

### 2. Decision Matrix Flow

```
backend_payload.intent
    ↓
    ├─ "add_transaction"
    │   ├─ need_classifier? → Classifier.classify()
    │   ├─ need_anomaly? → Anomaly.detect()
    │   └─ Repository.save_transaction()
    │
    ├─ "forecast"
    │   ├─ Repository.get_transactions()
    │   └─ Forecaster.forecast(horizon_days)
    │
    ├─ "monthly_report"
    │   └─ Repository.get_monthly_summary()
    │
    └─ "anomaly_explain"
        ├─ Repository.get_transactions()
        └─ Anomaly.detect(window_days)
```

### 3. Data Persistence Flow

```
Transaction Data
    ↓
Repository.save_transaction()
    ↓
SQLite INSERT
    ↓
Return transaction_id
    ↓
Store in backend_payload
    ↓
Return to Orchestrator
    ↓
Render to User
```

---

## Dual Output System

### LLM Response Format

```
ASSISTANT_VIEW:
✅ Transaksi dicatat: Pengeluaran Rp 120.000 untuk plastik kemasan

BACKEND_PAYLOAD:
```json
{
  "intent": "add_transaction",
  "confidence": 0.9,
  "transaction": { ... },
  "analysis": { ... },
  "clarifications": [],
  "errors": []
}
```
```

### Parsing Logic

```python
response_text = gemini_api.generate(prompt)
    ↓
assistant_view = extract_before("BACKEND_PAYLOAD:")
backend_payload = extract_json_after("BACKEND_PAYLOAD:")
    ↓
validate_with_pydantic(BackendPayload)
    ↓
return DualOutput(assistant_view, backend_payload)
```

---

## Service Integration

### Classifier

```python
# Input
transaction = {
    "description": "Beli plastik kemasan",
    "tags": ["kemasan"],
    "category": "auto"
}

# Process
category = nb_classifier.classify(transaction)
# Output: "operasional"

# Update
transaction["category"] = category
```

### Forecaster

```python
# Input
transactions = repo.get_transactions(user_id, limit=100)
horizon_days = 30

# Process
forecast = arima_forecaster.forecast(transactions, horizon_days)

# Output
{
    "success": True,
    "total_forecast": 3150000,
    "average_daily": 105000,
    "forecast_values": [100k, 102k, ...]
}
```

### Anomaly Detector

```python
# Input
transactions = repo.get_transactions(user_id, limit=100)
window_days = 30

# Process
anomalies = anomaly_detector.detect(transactions, window_days)

# Output
{
    "success": True,
    "anomalies_count": 2,
    "anomalies": [
        {"date": "2025-01-15", "amount": 500000, "deviation_pct": 150}
    ]
}
```

---

## Database Schema

### Tables

```sql
-- transactions table
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    channel TEXT NOT NULL,
    type TEXT NOT NULL,              -- expense | income
    amount_value REAL NOT NULL,
    amount_currency TEXT DEFAULT 'IDR',
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    description TEXT,
    counterparty TEXT,
    payment_method TEXT,
    category TEXT,
    tags TEXT,                       -- JSON array
    raw_text TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

-- analyses table
CREATE TABLE analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    analysis_type TEXT NOT NULL,    -- forecast | anomaly | report
    result TEXT NOT NULL,           -- JSON result
    created_at TEXT NOT NULL
);
```

### Indexes (Future)

```sql
CREATE INDEX idx_transactions_user_date ON transactions(user_id, date);
CREATE INDEX idx_transactions_category ON transactions(category);
CREATE INDEX idx_analyses_user_type ON analyses(user_id, analysis_type);
```

---

## API Integration Points

### 1. Google Gemini API

```python
import google.generativeai as genai

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-pro")

response = model.generate_content(prompt)
response_text = response.text
```

**Rate Limits:** 60 requests/minute (free tier)

### 2. Telegram Bot API

```python
from telegram.ext import Application, CommandHandler, MessageHandler

application = Application.builder().token(BOT_TOKEN).build()
application.add_handler(MessageHandler(filters.TEXT, handle_message))
application.run_polling()
```

**Webhook Alternative:**
```python
await bot.set_webhook(url="https://domain.com/tg_webhook")
```

---

## State Management

### Session State (Streamlit)

```python
if "messages" not in st.session_state:
    st.session_state.messages = []

st.session_state.messages.append({
    "role": "assistant",
    "content": assistant_view,
    "payload": backend_payload
})
```

### No Server-Side State

- All data persisted to database
- Stateless orchestrator
- Each request independent

---

## Error Handling

### Error Flow

```
User Input
    ↓
Try: Parse with LLM
    │
    ├─ Success → Continue
    │
    └─ Error → Catch
              ↓
          Log Error
              ↓
          Return Safe Message
              ↓
          Store in backend_payload.errors
```

### Error Types

1. **LLM Errors**
   - API key invalid
   - Rate limit exceeded
   - Timeout

2. **Parsing Errors**
   - Invalid JSON
   - Missing fields
   - Type mismatch

3. **Database Errors**
   - Connection failed
   - Insert failed
   - Constraint violation

---

## Security Architecture

### 1. Input Validation

```python
# Pydantic validates all inputs
class BackendPayload(BaseModel):
    intent: str
    confidence: float
    # ... strict typing
```

### 2. SQL Injection Prevention

```python
# Parameterized queries
cursor.execute(
    "INSERT INTO transactions VALUES (?, ?, ?)",
    (user_id, amount, date)
)
```

### 3. Secrets Management

```python
# Environment variables only
api_key = os.getenv("GEMINI_API_KEY")
# Never hardcoded
```

---

## Scalability Considerations

### Current (v0.1)

- SQLite (single file)
- Single process
- No caching
- Synchronous operations

### Future (v0.2+)

- PostgreSQL (multi-user)
- Horizontal scaling
- Redis caching
- Async operations
- Load balancing

---

## Monitoring & Observability

### Logs

```python
# Current: Print statements
print(f"Processing message: {user_text}")

# Future: Structured logging
logger.info("message_processed", user_id=user_id, intent=intent)
```

### Metrics (Future)

- Request latency
- LLM response time
- Error rates
- User activity

---

## Testing Strategy

### Unit Tests (Future)

```python
def test_classifier():
    transaction = create_test_transaction()
    category = nb_classifier.classify(transaction)
    assert category == "operasional"
```

### Integration Tests

```python
# test_scenarios.py (current)
def test_add_transaction():
    result = orchestrator.process_message("Beli plastik 100rb")
    assert result["status"] == "success"
```

### End-to-End Tests (Future)

- Streamlit UI testing
- Telegram bot simulation
- Full flow validation

---

## Deployment Architecture

### Development

```
Local Machine
    ↓
Streamlit Dev Server (port 8501)
    ↓
SQLite (local file)
    ↓
Gemini API (cloud)
```

### Production

```
Cloud Server (AWS/GCP/DO)
    ↓
Nginx Reverse Proxy (port 80/443)
    ↓
Streamlit (port 8501)
    ↓
PostgreSQL (managed service)
    ↓
Gemini API (cloud)
```

---

## Configuration Management

### Environment-Based

```python
# Development
DEBUG = True
DB_PATH = "./dev.db"

# Production
DEBUG = False
DB_PATH = "/var/lib/cuanbot/prod.db"
```

### Secrets Hierarchy

1. Environment variables (.env)
2. Streamlit secrets (secrets.toml)
3. Cloud secret managers (AWS Secrets Manager)

---

## Performance Characteristics

### Latency

- LLM call: ~2-5 seconds
- Database write: ~10ms
- Total response: ~2-6 seconds

### Throughput

- Current: ~10 requests/minute (LLM limited)
- Future: Can scale to 100s/minute with caching

---

## Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **UI** | Streamlit | Web interface |
| **Bot** | python-telegram-bot | Telegram integration |
| **LLM** | Google Gemini | Natural language processing |
| **Validation** | Pydantic | Data validation |
| **Database** | SQLite | Data persistence |
| **ML** | scikit-learn, statsmodels | Classification, forecasting |
| **Data** | pandas, numpy | Data manipulation |

---

**Architecture Version:** 0.1.0  
**Last Updated:** 2025-01-21  
**Status:** Production-Ready MVP
