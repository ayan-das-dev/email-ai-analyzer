#!/bin/bash
# Quick Start Script for Email AI Analyzer (Linux/Mac)

echo ""
echo "===================================="
echo " Email AI Summary & Job Analyzer"
echo "===================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found!"
    echo "Please install Python 3.9+ from https://www.python.org/"
    exit 1
fi

echo "[✓] Python found: $(python3 --version)"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[→] Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "[→] Installing dependencies..."
pip install -r requirements.txt --quiet

echo "[✓] Setup complete!"
echo ""
echo "Next steps:"
echo "1. Download credentials.json from Google Cloud Console"
echo "2. Create .env file with your Openrouter API key"
echo "3. Run: streamlit run app.py"
echo ""
echo "For detailed setup: Read SETUP_GUIDE.md"
echo ""
