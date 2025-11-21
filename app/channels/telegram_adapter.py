import os
from typing import Dict, Optional
from telegram import Update, Bot
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import asyncio


class TelegramAdapter:
    def __init__(self, bot_token: str, orchestrator):
        self.bot_token = bot_token
        self.orchestrator = orchestrator
        self.bot = Bot(token=bot_token)
        self.application = None
    
    def extract_message(self, update: Update) -> tuple[str, str]:
        user_id = str(update.effective_user.id)
        user_text = update.message.text
        return user_id, user_text
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id, user_text = self.extract_message(update)
        
        await update.message.reply_text("⏳ Memproses...")
        
        result = await asyncio.to_thread(
            self.orchestrator.process_message,
            user_text=user_text,
            channel="telegram",
            user_id=user_id
        )
        
        assistant_view = result.get("assistant_view", "Maaf, terjadi kesalahan.")
        
        max_length = 4000
        if len(assistant_view) > max_length:
            chunks = [assistant_view[i:i+max_length] for i in range(0, len(assistant_view), max_length)]
            for chunk in chunks:
                await update.message.reply_text(chunk)
        else:
            await update.message.reply_text(assistant_view)
    
    async def handle_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        welcome_message = """👋 Halo! Saya CuanBot, asisten keuangan untuk UMKM Anda.

Saya bisa membantu:
✅ Catat transaksi pemasukan/pengeluaran
📊 Buat laporan bulanan
📈 Prediksi pengeluaran
🔍 Deteksi transaksi tidak biasa

Contoh penggunaan:
- "Beli plastik kemasan 120rb tunai"
- "Terima pembayaran dari Toko A 500rb transfer"
- "Laporan bulan ini"
- "Prediksi 30 hari"

Silakan kirim pesan Anda!
"""
        await update.message.reply_text(welcome_message)
    
    def setup_handlers(self):
        self.application = Application.builder().token(self.bot_token).build()
        
        self.application.add_handler(CommandHandler("start", self.handle_start))
        self.application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def setup_webhook(self, webhook_url: str):
        await self.bot.set_webhook(url=webhook_url)
        print(f"Webhook set to: {webhook_url}")
    
    def run_polling(self):
        if not self.application:
            self.setup_handlers()
        
        print("🤖 Telegram bot started (polling mode)")
        self.application.run_polling(allowed_updates=Update.ALL_TYPES)
