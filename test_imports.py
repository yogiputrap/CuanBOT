#!/usr/bin/env python3

import sys
import importlib

print("🧪 Testing CuanBot Module Imports")
print("=" * 60)

modules_to_test = [
    ("app.schemas", "Pydantic schemas"),
    ("app.services.classifier", "Transaction classifier"),
    ("app.services.forecast", "ARIMA forecaster"),
    ("app.services.anomaly", "Anomaly detector"),
    ("app.storage.repo", "Database repository"),
    ("app.channels.telegram_adapter", "Telegram adapter"),
    ("app.channels.whatsapp_adapter", "WhatsApp adapter"),
]

success_count = 0
failed_count = 0

for module_name, description in modules_to_test:
    try:
        module = importlib.import_module(module_name)
        print(f"✅ {description:<30} ({module_name})")
        success_count += 1
    except Exception as e:
        print(f"❌ {description:<30} ({module_name})")
        print(f"   Error: {str(e)}")
        failed_count += 1

print("=" * 60)
print(f"Results: {success_count} passed, {failed_count} failed")

if failed_count == 0:
    print("🎉 All imports successful!")
    sys.exit(0)
else:
    print("⚠️  Some imports failed. Please install dependencies:")
    print("   pip install -r requirements.txt")
    sys.exit(1)
