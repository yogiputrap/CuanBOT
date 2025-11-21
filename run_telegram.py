import os
from dotenv import load_dotenv
from app.llm_client import GeminiClient
from app.channels.telegram_adapter import TelegramAdapter
from app.app import Orchestrator

load_dotenv()


def main():
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    api_key = os.getenv("GEMINI_API_KEY")
    timezone = os.getenv("ORG_TIMEZONE", "Asia/Jakarta")
    
    if not bot_token:
        print("❌ TELEGRAM_BOT_TOKEN tidak ditemukan di .env")
        return
    
    if not api_key:
        print("❌ GEMINI_API_KEY tidak ditemukan di .env")
        return
    
    llm_client = GeminiClient(api_key=api_key, timezone=timezone)
    orchestrator = Orchestrator(llm_client)
    
    telegram_adapter = TelegramAdapter(bot_token, orchestrator)
    telegram_adapter.setup_handlers()
    telegram_adapter.run_polling()


if __name__ == "__main__":
    main()
