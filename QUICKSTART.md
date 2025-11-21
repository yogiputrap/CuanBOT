# ⚡ Quick Start Guide - CuanBot v0.1

## 🚀 Setup dalam 5 Menit

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Setup Environment

```bash
# Copy template
cp .env.example .env

# Edit dengan API key Anda
nano .env
```

Minimal requirement:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3️⃣ Run Streamlit App

```bash
streamlit run app/app.py
```

Buka browser: `http://localhost:8501`

---

## 💬 Contoh Chat

### Tambah Transaksi

```
User: Beli plastik kemasan 120 ribu tunai barusan
Bot: ✅ Transaksi dicatat: Pengeluaran Rp 120.000 untuk plastik kemasan (tunai)
```

### Laporan Bulanan

```
User: Laporan bulan ini
Bot: 📊 Laporan November 2025:
     💰 Pemasukan: Rp 5.000.000
     💸 Pengeluaran: Rp 3.200.000
     📈 Net: Rp 1.800.000
```

### Prediksi

```
User: Prediksi 30 hari
Bot: 🔮 Prediksi 30 Hari ke Depan:
     Total Estimasi: Rp 3.150.000
     Rata-rata/Hari: Rp 105.000
```

---

## 📱 Setup Telegram Bot (Optional)

### 1. Buat Bot

1. Chat dengan [@BotFather](https://t.me/botfather)
2. Ketik `/newbot`
3. Ikuti instruksi
4. Copy token yang diberikan

### 2. Tambahkan Token

Edit `.env`:
```env
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```

### 3. Run Bot

```bash
python run_telegram.py
```

Chat bot Anda di Telegram!

---

## 🧪 Test Scenarios

Jalankan 5 test scenario otomatis:

```bash
python test_scenarios.py
```

Output:
- ✅ Add Transaction (Expense)
- ✅ Add Transaction (Income)
- ✅ Monthly Report
- ✅ Forecast 30 Days
- ✅ Anomaly Detection

---

## 🐛 Troubleshooting

### Error: "GEMINI_API_KEY tidak ditemukan"

**Solusi:** 
```bash
# Pastikan .env ada dan berisi GEMINI_API_KEY
cat .env | grep GEMINI_API_KEY
```

### Error: "No module named 'streamlit'"

**Solusi:**
```bash
pip install -r requirements.txt
```

### Error: Database locked

**Solusi:**
```bash
# Hapus database dan biarkan auto-recreate
rm cuanbot.db
```

### Telegram: "Unauthorized"

**Solusi:**
- Cek TELEGRAM_BOT_TOKEN di .env
- Pastikan token valid dari @BotFather

---

## 📊 View Database

Gunakan SQLite browser:

```bash
# Install sqlite3 (jika belum ada)
sudo apt-get install sqlite3

# Lihat isi database
sqlite3 cuanbot.db "SELECT * FROM transactions LIMIT 5;"
```

---

## 🎨 Customize

### Ubah Kategori Transaksi

Edit `app/services/classifier.py`:

```python
self.categories = {
    "operasional": ["plastik", "kemasan", ...],
    "gaji": ["gaji", "upah", ...],
    # Tambah kategori baru di sini
    "kategori_baru": ["keyword1", "keyword2"]
}
```

### Ubah Prompt LLM

Edit `app/llm_client.py` → method `_build_system_instruction()`

---

## 📖 Next Steps

1. ✅ Baca [README.md](README.md) untuk overview lengkap
2. ✅ Baca [API_DOCS.md](API_DOCS.md) untuk integrasi
3. ✅ Join community (coming soon)
4. ✅ Star repo jika berguna! ⭐

---

## 🆘 Need Help?

- **Issues:** Open issue di GitHub
- **Docs:** Lihat README.md & API_DOCS.md
- **Community:** (coming soon)

---

**Happy coding! 🚀**
