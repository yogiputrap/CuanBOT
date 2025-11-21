# 🚀 Deployment Guide - CuanBot v0.1

## 📦 Deployment Options

### Option 1: Streamlit Cloud (Easiest)

#### 1. Push to GitHub
```bash
git add .
git commit -m "Initial CuanBot v0.1"
git push origin main
```

#### 2. Deploy ke Streamlit Cloud

1. Pergi ke [share.streamlit.io](https://share.streamlit.io)
2. Login dengan GitHub
3. New app → pilih repo CuanBot
4. Main file: `app/app.py`
5. Advanced settings → Add secrets:
   ```toml
   GEMINI_API_KEY = "your_key"
   ORG_TIMEZONE = "Asia/Jakarta"
   ```
6. Deploy!

**URL:** `https://your-app.streamlit.app`

---

### Option 2: Docker Container

#### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### Build & Run

```bash
# Build image
docker build -t cuanbot:v0.1 .

# Run container
docker run -d \
  -p 8501:8501 \
  -e GEMINI_API_KEY="your_key" \
  -e ORG_TIMEZONE="Asia/Jakarta" \
  --name cuanbot \
  cuanbot:v0.1
```

#### Docker Compose

```yaml
version: '3.8'

services:
  cuanbot:
    build: .
    ports:
      - "8501:8501"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - ORG_TIMEZONE=Asia/Jakarta
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

Run:
```bash
docker-compose up -d
```

---

### Option 3: Heroku

#### 1. Create Files

**Procfile:**
```
web: streamlit run app/app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt:**
```
python-3.11.0
```

#### 2. Deploy

```bash
# Login
heroku login

# Create app
heroku create cuanbot-app

# Set config
heroku config:set GEMINI_API_KEY="your_key"
heroku config:set ORG_TIMEZONE="Asia/Jakarta"

# Deploy
git push heroku main
```

---

### Option 4: DigitalOcean / AWS / GCP

#### 1. Setup Server

```bash
# SSH ke server
ssh user@your-server-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python & pip
sudo apt install python3 python3-pip -y

# Clone repo
git clone https://github.com/your-username/cuanbot.git
cd cuanbot
```

#### 2. Setup Application

```bash
# Install dependencies
pip3 install -r requirements.txt

# Create .env
nano .env
# Add: GEMINI_API_KEY=your_key

# Test run
streamlit run app/app.py
```

#### 3. Setup Systemd Service

**`/etc/systemd/system/cuanbot.service`:**
```ini
[Unit]
Description=CuanBot Streamlit App
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/cuanbot
Environment="PATH=/home/ubuntu/.local/bin:/usr/bin"
ExecStart=/home/ubuntu/.local/bin/streamlit run app/app.py --server.port=8501
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# Enable & start
sudo systemctl enable cuanbot
sudo systemctl start cuanbot

# Check status
sudo systemctl status cuanbot
```

#### 4. Setup Nginx Reverse Proxy

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/cuanbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx

# Setup SSL (optional)
sudo certbot --nginx -d your-domain.com
```

---

## 📱 Telegram Bot Deployment

### Option 1: Polling (Simple)

```bash
# Run as background process
nohup python run_telegram.py > telegram.log 2>&1 &
```

### Option 2: Webhook (Recommended)

#### Setup FastAPI Webhook Server

**`telegram_webhook.py`:**
```python
from fastapi import FastAPI, Request
from telegram import Update
import os
from dotenv import load_dotenv
from app.llm_client import GeminiClient
from app.app import Orchestrator
from app.channels.telegram_adapter import TelegramAdapter

load_dotenv()

app = FastAPI()

llm_client = GeminiClient(api_key=os.getenv("GEMINI_API_KEY"))
orchestrator = Orchestrator(llm_client)
adapter = TelegramAdapter(os.getenv("TELEGRAM_BOT_TOKEN"), orchestrator)

@app.post("/tg_webhook")
async def webhook(request: Request):
    data = await request.json()
    update = Update.de_json(data, adapter.bot)
    await adapter.handle_message(update, None)
    return {"ok": True}

@app.get("/health")
def health():
    return {"status": "ok"}
```

**Run with Gunicorn:**
```bash
pip install fastapi uvicorn gunicorn

gunicorn telegram_webhook:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

**Set Webhook:**
```bash
curl -X POST "https://api.telegram.org/bot<YOUR_BOT_TOKEN>/setWebhook" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://your-domain.com/tg_webhook"}'
```

---

## 🗄️ Database Migration (SQLite → PostgreSQL)

### 1. Install PostgreSQL

```bash
pip install psycopg2-binary sqlalchemy
```

### 2. Update `app/storage/repo.py`

Replace SQLite connection with:
```python
from sqlalchemy import create_engine
engine = create_engine(os.getenv("DATABASE_URL"))
```

### 3. Set Environment

```env
DATABASE_URL=postgresql://user:password@localhost:5432/cuanbot
```

---

## 🔐 Security Checklist

- [ ] **Environment Variables**: Never commit `.env`
- [ ] **API Keys**: Use secret managers (AWS Secrets Manager, Vault)
- [ ] **HTTPS**: Enable SSL/TLS for production
- [ ] **Rate Limiting**: Add rate limiting to prevent abuse
- [ ] **Input Validation**: Already handled by Pydantic
- [ ] **SQL Injection**: Use parameterized queries (already implemented)
- [ ] **CORS**: Configure properly if exposing API
- [ ] **Authentication**: Add JWT/OAuth for multi-user

---

## 📊 Monitoring

### Application Logs

```bash
# View Streamlit logs
tail -f ~/.streamlit/logs/*.log

# View systemd logs
sudo journalctl -u cuanbot -f
```

### Health Check Endpoint

Add to Streamlit app:
```python
# app/app.py
import streamlit as st

if st.experimental_get_query_params().get("health"):
    st.write({"status": "ok", "version": "0.1"})
    st.stop()
```

Test: `curl http://localhost:8501/?health=1`

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

**`.github/workflows/deploy.yml`:**
```yaml
name: Deploy CuanBot

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run tests
        run: python test_scenarios.py
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
      
      - name: Deploy to production
        run: |
          # Your deployment script here
          echo "Deploying..."
```

---

## 📈 Scaling

### Horizontal Scaling

1. **Load Balancer**: Nginx / HAProxy
2. **Multiple Instances**: Run multiple Streamlit instances
3. **Shared Database**: PostgreSQL / MySQL
4. **Session Storage**: Redis for session management

### Vertical Scaling

1. **Increase Resources**: More RAM/CPU
2. **Database Optimization**: Indexes, query optimization
3. **Caching**: Redis for LLM responses

---

## 🆘 Rollback Strategy

```bash
# Keep previous version
docker tag cuanbot:v0.1 cuanbot:v0.1-backup

# If issues, rollback
docker stop cuanbot
docker rm cuanbot
docker run -d --name cuanbot cuanbot:v0.1-backup
```

---

## 📞 Support

- **Issues**: GitHub Issues
- **Email**: support@cuanbot.com (TBD)
- **Docs**: README.md, API_DOCS.md

---

**Deployment Checklist:**
- [ ] Environment variables set
- [ ] Dependencies installed
- [ ] Database configured
- [ ] SSL/TLS enabled
- [ ] Monitoring setup
- [ ] Backup strategy
- [ ] Health checks working
- [ ] Logs accessible

---

**Good luck with your deployment! 🚀**
