# 📁 CuanBot Project Structure

## Complete File Tree

```
CuanBOT/
│
├── 📄 README.md                      # Main documentation
├── 📄 QUICKSTART.md                  # 5-minute setup guide
├── 📄 API_DOCS.md                    # API documentation
├── 📄 DEPLOYMENT.md                  # Deployment guides
├── 📄 CONTRIBUTING.md                # Contribution guidelines
├── 📄 CHANGELOG.md                   # Version history
├── 📄 LICENSE                        # MIT License
│
├── ⚙️  .env.example                   # Environment template
├── 🚫 .gitignore                     # Git ignore rules
├── 📦 requirements.txt               # Python dependencies
│
├── 🔧 setup.sh                       # Setup script
├── 🚀 run.sh                         # Run script (streamlit/telegram/test)
├── 🤖 run_telegram.py                # Telegram bot entry point
├── 🧪 test_scenarios.py              # Test 5 scenarios
├── 📊 sample_data.py                 # Generate sample transactions
│
└── app/                              # Main application package
    ├── __init__.py
    │
    ├── 🎨 app.py                     # Streamlit UI + Orchestrator
    ├── 🤖 llm_client.py              # Gemini API client
    ├── 📋 schemas.py                 # Pydantic data models
    │
    ├── services/                     # Business logic services
    │   ├── __init__.py
    │   ├── classifier.py             # Transaction categorization
    │   ├── forecast.py               # ARIMA forecasting
    │   └── anomaly.py                # Anomaly detection
    │
    ├── storage/                      # Data persistence layer
    │   ├── __init__.py
    │   └── repo.py                   # SQLite repository
    │
    └── channels/                     # Multi-channel adapters
        ├── __init__.py
        ├── telegram_adapter.py       # Telegram Bot API
        └── whatsapp_adapter.py       # WhatsApp stub (future)
```

---

## 📂 Directory Breakdown

### Root Level

| File/Dir | Purpose | Important? |
|----------|---------|-----------|
| `README.md` | Main documentation | ⭐⭐⭐ |
| `QUICKSTART.md` | 5-minute getting started | ⭐⭐⭐ |
| `API_DOCS.md` | API reference | ⭐⭐ |
| `DEPLOYMENT.md` | Production deployment | ⭐⭐ |
| `requirements.txt` | Python dependencies | ⭐⭐⭐ |
| `.env.example` | Environment template | ⭐⭐⭐ |
| `setup.sh` | Automated setup | ⭐⭐ |
| `run.sh` | Quick run commands | ⭐⭐ |

### `/app` - Core Application

| File | Purpose | Lines | Complexity |
|------|---------|-------|-----------|
| `app.py` | Main UI + Orchestrator | ~250 | 🟡 Medium |
| `llm_client.py` | Gemini integration | ~180 | 🟡 Medium |
| `schemas.py` | Data models | ~40 | 🟢 Low |

### `/app/services` - Business Logic

| File | Purpose | Lines | Complexity |
|------|---------|-------|-----------|
| `classifier.py` | Categorize transactions | ~50 | 🟢 Low |
| `forecast.py` | Predict expenses | ~70 | 🟡 Medium |
| `anomaly.py` | Detect anomalies | ~80 | 🟡 Medium |

### `/app/storage` - Data Layer

| File | Purpose | Lines | Complexity |
|------|---------|-------|-----------|
| `repo.py` | SQLite operations | ~180 | 🟡 Medium |

### `/app/channels` - Integrations

| File | Purpose | Lines | Complexity |
|------|---------|-------|-----------|
| `telegram_adapter.py` | Telegram bot | ~90 | 🟡 Medium |
| `whatsapp_adapter.py` | WhatsApp stub | ~30 | 🟢 Low |

---

## 🔄 Data Flow Diagram

```
┌─────────────┐
│    User     │
│  (Streamlit │
│  /Telegram) │
└──────┬──────┘
       │
       │ user_text
       ▼
┌─────────────┐
│ Orchestrator│
│  (app.py)   │
└──────┬──────┘
       │
       │ generate()
       ▼
┌─────────────┐
│ LLM Client  │
│(llm_client) │
└──────┬──────┘
       │
       │ DualOutput
       ▼
┌─────────────┐
│  Payload    │◄─────────┐
│   Parser    │          │
└──────┬──────┘          │
       │                 │
       │ backend_payload │
       ▼                 │
┌─────────────┐          │
│  Decision   │          │
│   Matrix    │          │
└──────┬──────┘          │
       │                 │
   ┌───┴───┬───────┬─────┴──┐
   │       │       │        │
   ▼       ▼       ▼        ▼
┌──────┐┌──────┐┌──────┐┌──────┐
│Class-││Fore- ││Anom- ││ DB   │
│ifier ││caster││aly  ││Repo  │
└──────┘└──────┘└──────┘└──────┘
   │       │       │        │
   └───┬───┴───────┴────────┘
       │
       │ results
       ▼
┌─────────────┐
│   Persist   │
│   to DB     │
└──────┬──────┘
       │
       │ assistant_view
       ▼
┌─────────────┐
│   Render    │
│   to User   │
└─────────────┘
```

---

## 🗄️ Database Schema

### `transactions` table

```sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    channel TEXT NOT NULL,
    type TEXT NOT NULL,              -- 'expense' | 'income'
    amount_value REAL NOT NULL,
    amount_currency TEXT DEFAULT 'IDR',
    date TEXT NOT NULL,              -- YYYY-MM-DD
    time TEXT NOT NULL,              -- HH:MM:SS
    description TEXT,
    counterparty TEXT,
    payment_method TEXT,             -- 'cash' | 'transfer' | 'e-wallet' | 'kredit'
    category TEXT,                   -- 'operasional' | 'gaji' | etc.
    tags TEXT,                       -- JSON array
    raw_text TEXT,                   -- Original user message
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
```

### `analyses` table

```sql
CREATE TABLE analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    analysis_type TEXT NOT NULL,     -- 'forecast' | 'anomaly' | 'monthly_report'
    result TEXT NOT NULL,            -- JSON result
    created_at TEXT NOT NULL
);
```

---

## 🔌 External Dependencies

### Python Packages

```
streamlit           # Web UI framework
google-generativeai # Gemini API
pydantic            # Data validation
python-telegram-bot # Telegram integration
python-dotenv       # Environment management
pandas              # Data manipulation
numpy               # Numerical operations
scikit-learn        # ML utilities
statsmodels         # Time series forecasting
requests            # HTTP client
```

### External Services

```
Google Gemini API   # LLM processing
Telegram Bot API    # Messaging (optional)
WhatsApp API        # Messaging (future)
```

---

## 📊 Code Statistics

```
Total Files:        27
Python Files:       15
Documentation:      7
Config Files:       3
Scripts:            2

Total Lines:        ~2,500
Python Code:        ~1,800
Documentation:      ~700
```

---

## 🎯 Entry Points

### For Users

```bash
# Web UI
streamlit run app/app.py

# Telegram Bot
python run_telegram.py
```

### For Developers

```bash
# Test scenarios
python test_scenarios.py

# Generate sample data
python sample_data.py

# Clear database
python sample_data.py clear
```

### For DevOps

```bash
# Quick setup
./setup.sh

# Run specific mode
./run.sh streamlit
./run.sh telegram
./run.sh test
```

---

## 🔧 Configuration Files

### `.env` (not committed)

```env
GEMINI_API_KEY=your_key_here
TELEGRAM_BOT_TOKEN=your_token_here
ORG_TIMEZONE=Asia/Jakarta
DB_PATH=./cuanbot.db
```

### `.gitignore`

Ignores:
- `__pycache__/`
- `*.pyc`
- `.env`
- `*.db`
- `.vscode/`
- `.idea/`

---

## 📝 Important Notes

1. **Database**: SQLite by default, can upgrade to PostgreSQL
2. **LLM**: Requires valid Gemini API key
3. **State**: Currently stateless (no session management)
4. **Auth**: No authentication in v0.1
5. **Scale**: Designed for single-user, can be extended

---

## 🔜 Roadmap

See [CHANGELOG.md](CHANGELOG.md) for planned features.

---

**Last Updated:** 2025-01-21  
**Version:** 0.1.0
