import os
from dotenv import load_dotenv
from app.llm_client import GeminiClient
from app.app import Orchestrator

load_dotenv()


def test_scenario(orchestrator: Orchestrator, scenario_name: str, user_text: str):
    print(f"\n{'='*60}")
    print(f"🧪 Test: {scenario_name}")
    print(f"{'='*60}")
    print(f"📝 Input: {user_text}")
    print()
    
    result = orchestrator.process_message(
        user_text=user_text,
        channel="test",
        user_id="test_user_001"
    )
    
    print(f"✅ Status: {result.get('status')}")
    print(f"\n💬 Assistant View:\n{result.get('assistant_view')}")
    
    payload = result.get('payload', {})
    print(f"\n🔧 Intent: {payload.get('intent')}")
    print(f"🎯 Confidence: {payload.get('confidence')}")
    
    if result.get('transaction_id'):
        print(f"💾 Transaction ID: {result.get('transaction_id')}")
    
    if payload.get('clarifications'):
        print(f"❓ Clarifications: {payload.get('clarifications')}")
    
    if payload.get('errors'):
        print(f"❌ Errors: {payload.get('errors')}")
    
    print(f"\n{'='*60}\n")


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY tidak ditemukan di .env")
        return
    
    print("🚀 Memulai CuanBot v0.1 Test Scenarios...")
    
    llm_client = GeminiClient(api_key=api_key, timezone="Asia/Jakarta")
    orchestrator = Orchestrator(llm_client)
    
    scenarios = [
        ("1. Add Transaction (Expense)", "Beli plastik kemasan 120 ribu tunai barusan"),
        ("2. Add Transaction (Income)", "Terima pembayaran dari Toko A 500rb transfer kemarin"),
        ("3. Monthly Report", "Tampilkan laporan bulan ini"),
        ("4. Forecast 30 Days", "Prediksi pengeluaran 30 hari ke depan"),
        ("5. Anomaly Detection", "Ada transaksi tidak biasa?"),
    ]
    
    for scenario_name, user_text in scenarios:
        try:
            test_scenario(orchestrator, scenario_name, user_text)
        except Exception as e:
            print(f"❌ Error in {scenario_name}: {str(e)}\n")
    
    print("✅ Semua test scenarios selesai!")


if __name__ == "__main__":
    main()
