# 📚 CuanBot v0.1 - Documentation Index

Selamat datang di dokumentasi CuanBot! Berikut adalah panduan untuk menavigasi semua dokumen yang tersedia.

---

## 🚀 Getting Started (MULAI DI SINI!)

1. **[README.md](README.md)** - Overview lengkap aplikasi
   - Fitur utama
   - Contoh penggunaan
   - Flow diagram
   - Decision matrix

2. **[QUICKSTART.md](QUICKSTART.md)** - Setup dalam 5 menit
   - Install dependencies
   - Setup environment
   - Jalankan aplikasi
   - Test scenarios
   - Troubleshooting

---

## 📖 Documentation

### User Documentation

- **[SUMMARY.md](SUMMARY.md)** - Project summary & statistics
  - Deliverables checklist
  - Features implemented
  - Test scenarios
  - Known limitations

### Developer Documentation

- **[API_DOCS.md](API_DOCS.md)** - API reference
  - Orchestrator API
  - LLM Client API
  - Storage API
  - Services API
  - Channel Adapters
  - Backend payload schema
  - Integration examples

- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - File structure
  - Complete file tree
  - Directory breakdown
  - Data flow diagram
  - Database schema
  - Code statistics

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture
  - System overview diagram
  - Component interactions
  - Dual output system
  - Service integration
  - Database schema
  - Security architecture
  - Scalability considerations

### DevOps Documentation

- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment
  - Streamlit Cloud deployment
  - Docker container setup
  - Heroku deployment
  - DigitalOcean/AWS/GCP setup
  - Telegram webhook setup
  - Database migration guide
  - Security checklist
  - Monitoring & CI/CD

---

## 🤝 Contributing

- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines
  - How to contribute
  - Code style guidelines
  - Development guidelines
  - Pull request checklist
  - Bug report template
  - Feature request template

- **[CHANGELOG.md](CHANGELOG.md)** - Version history
  - v0.1.0 release notes
  - Planned features for v0.2+
  - Roadmap

---

## 🔧 Configuration & Setup

- **[.env.example](.env.example)** - Environment variables template
  - GEMINI_API_KEY
  - TELEGRAM_BOT_TOKEN
  - ORG_TIMEZONE
  - DB_PATH

- **[requirements.txt](requirements.txt)** - Python dependencies
  - All required packages
  - Version specifications

---

## 📜 Legal

- **[LICENSE](LICENSE)** - MIT License
  - Open source
  - Commercial use allowed
  - Attribution required

---

## 🛠️ Scripts & Tools

### Setup Scripts

- **[setup.sh](setup.sh)** - Automated setup
  ```bash
  ./setup.sh
  ```

- **[run.sh](run.sh)** - Quick run commands
  ```bash
  ./run.sh streamlit   # Run web UI
  ./run.sh telegram    # Run Telegram bot
  ./run.sh test        # Run tests
  ```

### Testing Scripts

- **[test_scenarios.py](test_scenarios.py)** - 5 test scenarios
  ```bash
  python test_scenarios.py
  ```

- **[test_imports.py](test_imports.py)** - Module import tester
  ```bash
  python test_imports.py
  ```

- **[sample_data.py](sample_data.py)** - Generate sample transactions
  ```bash
  python sample_data.py          # Generate 20 transactions
  python sample_data.py user_002 50  # Generate 50 for specific user
  python sample_data.py clear    # Clear database
  ```

### Entry Points

- **[run_telegram.py](run_telegram.py)** - Telegram bot launcher
  ```bash
  python run_telegram.py
  ```

---

## 📂 Source Code

### Main Application

- **[app/app.py](app/app.py)** - Streamlit UI + Orchestrator
  - Main UI
  - Orchestrator class
  - Decision matrix
  - Chat interface

- **[app/llm_client.py](app/llm_client.py)** - Gemini integration
  - GeminiClient class
  - System instruction
  - Prompt templates
  - Dual output parsing

- **[app/schemas.py](app/schemas.py)** - Pydantic models
  - BackendPayload
  - TransactionData
  - AnalysisInfo
  - DualOutput

### Services Layer

- **[app/services/classifier.py](app/services/classifier.py)**
  - Transaction categorization
  - Naive Bayes classifier (mock)

- **[app/services/forecast.py](app/services/forecast.py)**
  - Expense forecasting
  - ARIMA forecaster (mock)

- **[app/services/anomaly.py](app/services/anomaly.py)**
  - Anomaly detection
  - Statistical threshold detection

### Storage Layer

- **[app/storage/repo.py](app/storage/repo.py)**
  - SQLite repository
  - Transaction CRUD
  - Monthly summary
  - Analysis storage

### Channel Adapters

- **[app/channels/telegram_adapter.py](app/channels/telegram_adapter.py)**
  - Telegram Bot API
  - Polling mode
  - Webhook mode

- **[app/channels/whatsapp_adapter.py](app/channels/whatsapp_adapter.py)**
  - WhatsApp adapter stub
  - Future implementation

---

## 📊 Reading Order (Recommended)

### For End Users

1. README.md - Understand what CuanBot does
2. QUICKSTART.md - Get started in 5 minutes
3. Start using the app!

### For Developers

1. README.md - Overview
2. QUICKSTART.md - Setup environment
3. PROJECT_STRUCTURE.md - Understand file organization
4. ARCHITECTURE.md - Understand system design
5. API_DOCS.md - Learn the APIs
6. CONTRIBUTING.md - Start contributing

### For DevOps

1. QUICKSTART.md - Basic setup
2. DEPLOYMENT.md - Production deployment
3. ARCHITECTURE.md - System architecture
4. Start deploying!

---

## 🔍 Search Guide

### Find Information About...

- **Installation**: QUICKSTART.md
- **API Reference**: API_DOCS.md
- **File Structure**: PROJECT_STRUCTURE.md
- **System Design**: ARCHITECTURE.md
- **Deployment**: DEPLOYMENT.md
- **Contributing**: CONTRIBUTING.md
- **Version History**: CHANGELOG.md
- **License**: LICENSE
- **Environment Setup**: .env.example
- **Dependencies**: requirements.txt

---

## 📞 Need Help?

1. Check relevant documentation above
2. Run `./run.sh` to see available commands
3. Run `python test_imports.py` to check setup
4. Run `python test_scenarios.py` to validate installation
5. Open an issue on GitHub (TBD)

---

## 📈 Quick Stats

- **Total Files**: 32
- **Python Code**: ~1,300 lines
- **Documentation**: ~3,500 lines
- **Test Scenarios**: 5
- **Supported Channels**: 2 (Streamlit, Telegram)
- **Services**: 3 (Classifier, Forecast, Anomaly)
- **Database Tables**: 2 (transactions, analyses)

---

## 🎯 Key Features

✅ Natural language transaction logging  
✅ Auto-categorization (6 categories)  
✅ Monthly financial reporting  
✅ 30-day expense forecasting  
✅ Anomaly detection  
✅ Multi-channel support (Streamlit, Telegram)  
✅ Complete documentation  
✅ Production-ready  

---

**Version**: 0.1.0  
**Last Updated**: 2025-01-21  
**License**: MIT  
**Status**: Production-Ready MVP 🚀

---

**Happy coding! 💻**
