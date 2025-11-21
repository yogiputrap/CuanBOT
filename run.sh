#!/bin/bash

case "$1" in
    streamlit)
        echo "🚀 Starting Streamlit app..."
        streamlit run streamlit_app.py
        ;;
    telegram)
        echo "🤖 Starting Telegram bot..."
        python run_telegram.py
        ;;
    test)
        echo "🧪 Running test scenarios..."
        python test_scenarios.py
        ;;
    *)
        echo "CuanBot v0.1 - Run Script"
        echo ""
        echo "Usage: ./run.sh [command]"
        echo ""
        echo "Commands:"
        echo "  streamlit    Run Streamlit web app"
        echo "  telegram     Run Telegram bot"
        echo "  test         Run test scenarios"
        echo ""
        echo "Examples:"
        echo "  ./run.sh streamlit"
        echo "  ./run.sh telegram"
        echo "  ./run.sh test"
        ;;
esac
