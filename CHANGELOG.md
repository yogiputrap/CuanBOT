# Changelog

All notable changes to CuanBot will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-01-21

### 🎉 Initial Release

#### Added
- **Core Features**
  - Natural language transaction logging (expense/income)
  - Dual output system (assistant_view + backend_payload)
  - Auto-categorization with Naive Bayes classifier
  - Monthly financial reporting
  - 30-day expense forecasting (mock ARIMA)
  - Anomaly detection for unusual transactions

- **Multi-Channel Support**
  - Streamlit web UI with chat interface
  - Telegram Bot integration (polling + webhook ready)
  - WhatsApp adapter stub (for future development)

- **Architecture**
  - Orchestrator pattern for workflow management
  - Pydantic schemas for type safety
  - SQLite repository for data persistence
  - Modular service layer (classifier, forecast, anomaly)
  - Pluggable channel adapters

- **Developer Experience**
  - Comprehensive README with examples
  - API documentation (API_DOCS.md)
  - Quick start guide (QUICKSTART.md)
  - Deployment guide (DEPLOYMENT.md)
  - Contributing guidelines
  - Setup scripts (setup.sh, run.sh)
  - Test scenarios for validation

- **Infrastructure**
  - Environment-based configuration
  - SQLite database with auto-initialization
  - Error handling and logging
  - Debug mode for payload inspection

#### Technical Details
- **LLM Integration**: Google Gemini (gemini-pro)
- **Database**: SQLite (upgradable to PostgreSQL)
- **UI Framework**: Streamlit 1.28+
- **Bot Framework**: python-telegram-bot 20.0+
- **Data Validation**: Pydantic 2.0+
- **ML Libraries**: scikit-learn, statsmodels, numpy, pandas

#### Categories Supported
- Operasional (operational expenses)
- Gaji (salary/wages)
- Inventory (stock/goods)
- Marketing (advertising/promotion)
- Utilitas (utilities)
- Lain-lain (miscellaneous)

#### Known Limitations
- Forecasting is mock-based (not trained ARIMA)
- Single-user mode only
- No authentication/authorization
- WhatsApp integration is stub only
- SQLite may not scale for high-traffic production

---

## [Unreleased]

### Planned for v0.2
- [ ] Multi-user authentication system
- [ ] Real ARIMA model training
- [ ] Interactive charts and visualizations
- [ ] Export reports to PDF/Excel
- [ ] Receipt OCR for automated entry
- [ ] Multi-currency support
- [ ] Budget planning features
- [ ] Email notifications
- [ ] Mobile app (React Native)
- [ ] PostgreSQL migration guide

### Planned for v0.3+
- [ ] WhatsApp Business API integration
- [ ] Voice input support
- [ ] Recurring transaction templates
- [ ] Cash flow projections
- [ ] Tax report generation
- [ ] Integration with accounting software
- [ ] Team collaboration features
- [ ] API rate limiting
- [ ] Advanced analytics dashboard

---

## Release Notes Template

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added
- New feature descriptions

### Changed
- Changes to existing functionality

### Deprecated
- Features that will be removed soon

### Removed
- Features removed in this release

### Fixed
- Bug fixes

### Security
- Security fixes
```

---

**Note:** This is version 0.1.0 - the initial release. Expect breaking changes in minor versions until v1.0.0 is released.
