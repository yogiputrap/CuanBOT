#!/bin/bash

echo "🤖 CuanBot v0.1 - Setup Script"
echo "==============================="
echo ""

# Check Python version
echo "📌 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python $python_version detected"
echo ""

# Create virtual environment (optional)
read -p "📦 Create virtual environment? (y/n): " create_venv
if [ "$create_venv" = "y" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
    echo "Activate with: source venv/bin/activate"
    echo ""
fi

# Install dependencies
read -p "📥 Install dependencies from requirements.txt? (y/n): " install_deps
if [ "$install_deps" = "y" ]; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    echo "✅ Dependencies installed"
    echo ""
fi

# Setup .env file
if [ ! -f .env ]; then
    echo "🔑 Setting up .env file..."
    cp .env.example .env
    echo "✅ .env file created from template"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your API keys:"
    echo "   - GEMINI_API_KEY (required)"
    echo "   - TELEGRAM_BOT_TOKEN (optional)"
    echo ""
    read -p "Open .env now? (y/n): " open_env
    if [ "$open_env" = "y" ]; then
        ${EDITOR:-nano} .env
    fi
else
    echo "✅ .env file already exists"
    echo ""
fi

# Create database directory
mkdir -p data
echo "✅ Data directory created"
echo ""

# Test import
echo "🧪 Testing Python imports..."
python3 -c "from app import schemas, llm_client; print('✅ All imports successful')" 2>&1
echo ""

echo "==============================="
echo "✅ Setup complete!"
echo ""
echo "📚 Next steps:"
echo "   1. Edit .env and add your GEMINI_API_KEY"
echo "   2. Run Streamlit: streamlit run app/app.py"
echo "   3. Run Telegram bot: python run_telegram.py"
echo "   4. Test scenarios: python test_scenarios.py"
echo ""
echo "📖 Documentation:"
echo "   - README.md          : Overview"
echo "   - QUICKSTART.md      : Quick start guide"
echo "   - API_DOCS.md        : API documentation"
echo "   - DEPLOYMENT.md      : Deployment guide"
echo ""
echo "Happy coding! 🚀"
