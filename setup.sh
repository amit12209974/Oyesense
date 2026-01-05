#!/bin/bash

# Setup script for Intelligent Browser Testing Agent

echo "🤖 Setting up Intelligent Browser Testing Agent..."
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment (optional but recommended)
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Create screenshots directory
echo ""
echo "Creating screenshots directory..."
mkdir -p screenshots

# Check .env file
echo ""
if [ -f .env ]; then
    echo "✅ .env file found"
else
    echo "⚠️  .env file not found. Creating template..."
    echo "GOOGLE_API_KEY=your_api_key_here" > .env
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run Streamlit: streamlit run app.py"
echo ""
echo "The browser will open automatically at http://localhost:8501"
