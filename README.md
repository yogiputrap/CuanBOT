# 🤖 CuanBot v0.1

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Beta-yellow.svg)]()

Asisten keuangan cerdas berbasis AI untuk UMKM Indonesia, menggunakan **Streamlit + Gemini + Telegram**.

## 🎯 Fitur Utama

### ✅ Pencatatan Transaksi Otomatis
- **Natural Language Processing**: Cukup chat seperti biasa
  - "Beli plastik kemasan 120rb tunai"
  - "Terima pembayaran dari Toko A 500rb transfer"
- **Dual Output System**: 
  - `assistant_view` → Teks ramah untuk user
  - `backend_payload` → JSON terstruktur untuk sistem

### 📊 Analisis & Prediksi
- **Auto Classifier**: Kategorisasi otomatis transaksi (operasional, gaji, inventory, dll)
- **ARIMA Forecaster**: Prediksi pengeluaran 7-90 hari ke depan
- **Anomaly Detector**: Deteksi transaksi tidak biasa

### 💬 Multi-Channel
- **Streamlit UI** (ready)
- **Telegram Bot** (ready)
- **WhatsApp** (adapter ready, webhook TBD)

---

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Clone repository
git clone <repo-url>
cd CuanBOT

# Install dependencies
pip install -r requirements.txt

# Copy dan edit environment variables
cp .env.example .env
nano .env
```

Edit `.env`:
```env
GEMINI_API_KEY=your_gemini_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
ORG_TIMEZONE=Asia/Jakarta
DB_PATH=./cuanbot.db
```

### 2. Jalankan Streamlit (Local)

```bash
# Cara 1: Menggunakan wrapper (recommended)
streamlit run streamlit_app.py

# Cara 2: Menggunakan run.sh
./run.sh streamlit
```

Akses: `http://localhost:8501`

### 3. Jalankan Telegram Bot (Polling)

```bash
python run_telegram.py
```

Bot akan mulai listening untuk pesan dari Telegram.

---

## 📁 Struktur Aplikasi

```
/app
  app.py                  # Streamlit UI + Orchestrator
  llm_client.py           # Gemini API client + prompt template
  schemas.py              # Pydantic models (BackendPayload, etc)
  
  /services
    classifier.py         # Naive Bayes classifier (mock v0.1)
    forecast.py           # ARIMA forecaster (mock v0.1)
    anomaly.py            # Anomaly detector
  
  /storage
    repo.py               # SQLite repository (transaksi & analisis)
  
  /channels
    telegram_adapter.py   # Telegram Bot API integration
    whatsapp_adapter.py   # WhatsApp stub (for future)

run_telegram.py           # Entry point untuk Telegram bot
.env.example              # Template environment variables
requirements.txt          # Python dependencies
```

---

## 🔄 User Flow (End-to-End)

```mermaid
graph TD
    A[User kirim pesan] --> B[Wrapper Prompt dibentuk]
    B --> C[Kirim ke Gemini]
    C --> D[Gemini: Dual Output]
    D --> E[Orchestrator cek payload]
    E --> F{need_classifier?}
    F -->|Yes| G[Panggil nb_classifier]
    F -->|No| H{need_forecast?}
    G --> H
    H -->|Yes| I[Panggil arima_forecaster]
    H -->|No| J{need_anomaly?}
    I --> J
    J -->|Yes| K[Panggil anomaly_detector]
    J -->|No| L[Persist to DB]
    K --> L
    L --> M[Render assistant_view]
    M --> N[Selesai]
```

---

## 🧪 Contoh Penggunaan

### 1. Tambah Transaksi Pengeluaran

**Input:**
```
Beli plastik kemasan 120 ribu tunai barusan
```

**Output (assistant_view):**
```
✅ Transaksi dicatat: Pengeluaran Rp 120.000 untuk plastik kemasan (tunai)
```

**Backend Payload:**
```json
{
  "intent": "add_transaction",
  "confidence": 0.86,
  "channel": "streamlit",
  "transaction": {
    "type": "expense",
    "amount": {"value": 120000, "currency": "IDR"},
    "date": "2025-01-21",
    "time": "11:00:00",
    "description": "Plastik kemasan",
    "payment_method": "cash",
    "category": "operasional",
    "tags": ["kemasan"]
  }
}
```

### 2. Laporan Bulanan

**Input:**
```
Tampilkan laporan bulan ini
```

**Output:**
```
📊 Laporan Januari 2025:
💰 Pemasukan: Rp 5.000.000
💸 Pengeluaran: Rp 3.200.000
📈 Net: Rp 1.800.000

Per Kategori:
• operasional: Rp 1.500.000 (12 transaksi)
• gaji: Rp 1.000.000 (2 transaksi)
• utilitas: Rp 700.000 (5 transaksi)
```

### 3. Prediksi 30 Hari

**Input:**
```
Prediksi pengeluaran 30 hari ke depan
```

**Output:**
```
🔮 Prediksi 30 Hari ke Depan:
Total Estimasi: Rp 3.150.000
Rata-rata/Hari: Rp 105.000

Berdasarkan pola transaksi 7 hari terakhir.
```

---

## 🛠️ Decision Matrix (Orchestrator)

| Kondisi dari `backend_payload` | Aksi Layanan |
|-------------------------------|-------------|
| `intent=add_transaction` & `need_classifier=true` | Panggil `nb_classifier()` → set category |
| `intent=forecast` | `arima_forecaster(horizon_days)` → hasil ke `analysis` |
| `intent=monthly_report` | Agregasi DB → buat ringkasan |
| `intent=anomaly_explain` | `anomaly_detector(window)` → jelaskan |
| `clarifications` ≠ ∅ | Tanyakan 1 pertanyaan → tunggu jawab |
| `errors` ≠ ∅ | Tampilkan pesan aman + log |

---

## 📡 Integrasi Telegram

### Setup Webhook (Production)

```python
import asyncio
from app.channels.telegram_adapter import TelegramAdapter

async def setup():
    adapter = TelegramAdapter(bot_token, orchestrator)
    await adapter.setup_webhook("https://your-domain.com/tg_webhook")

asyncio.run(setup())
```

### Handle Webhook (FastAPI Example)

```python
from fastapi import FastAPI, Request
from app.channels.telegram_adapter import TelegramAdapter

app = FastAPI()
adapter = TelegramAdapter(bot_token, orchestrator)

@app.post("/tg_webhook")
async def telegram_webhook(request: Request):
    update_dict = await request.json()
    update = Update.de_json(update_dict, adapter.bot)
    await adapter.handle_message(update, None)
    return {"ok": True}
```

---

## 🧩 State Machine (Sederhana)

```
IDLE → GOT_MESSAGE → LLM_PARSE 
  → (NEED_CLF? Y:N) 
  → (NEED_FCST? Y:N) 
  → (NEED_ANOM? Y:N) 
  → PERSIST → RENDER → IDLE
```

**Fallback:** 
- Jika `errors ≠ ∅` → tampilkan pesan aman + log

---

## ✅ Definition of Done (v0.1)

- [x] LLM selalu mengembalikan dual output
- [x] `nb_classifier` & `arima_forecaster` mocked namun terhubung
- [x] Penyimpanan transaksi dasar berfungsi (SQLite)
- [x] Satu jalur Telegram adapter siap (polling + webhook ready)
- [x] Tes 5 skenario: `add_transaction`, `monthly_report`, `forecast`, `anomaly_explain`, klarifikasi

---

## 🔐 Security Notes

- **Jangan commit `.env`** (sudah di `.gitignore`)
- **API Keys**: Simpan di environment variables atau secret manager
- **Database**: Gunakan connection pooling untuk production
- **Webhook**: Gunakan HTTPS + token verification

---

## 🚧 Roadmap v0.2+

- [ ] Multi-user authentication
- [ ] Web dashboard dengan chart interaktif
- [ ] Export laporan ke PDF/Excel
- [ ] WhatsApp Business API integration
- [ ] Real ARIMA training (bukan mock)
- [ ] Receipt OCR untuk scan nota
- [ ] Multi-currency support

---

## 📝 License

MIT License - Silakan gunakan untuk keperluan komersial atau pribadi.

---

## 🤝 Contributing

Pull requests welcome! Untuk perubahan besar, silakan buka issue terlebih dahulu.

---

## 💬 Support

Jika ada pertanyaan, silakan buka issue atau hubungi tim pengembang.

---

**Built with ❤️ for UMKM Indonesia**
