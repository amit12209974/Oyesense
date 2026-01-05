#!/bin/bash

# ==============================================================================
# RUN ME FIRST - Complete Setup and Demo
# ==============================================================================

echo "🤖 Intelligent Browser Testing Agent - Setup & Demo"
echo "===================================================================="
echo ""

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: Please run this from the Amit directory"
    echo "   cd /Users/kcharan/Desktop/Amit"
    echo "   ./RUN_ME.sh"
    exit 1
fi

echo "📁 Project Directory: $(pwd)"
echo ""

# Step 1: Check Python
echo "Step 1/4: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Python found: $PYTHON_VERSION"
else
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi
echo ""

# Step 2: Check/Install dependencies
echo "Step 2/4: Installing dependencies..."
echo "This might take a minute..."

if pip3 install -q -r requirements.txt; then
    echo "✅ All dependencies installed"
else
    echo "⚠️  Some dependencies may have failed. Continuing anyway..."
fi
echo ""

# Step 3: Create screenshots directory
echo "Step 3/4: Creating screenshots directory..."
mkdir -p screenshots
echo "✅ Screenshots directory ready"
echo ""

# Step 4: Check API key
echo "Step 4/4: Checking API key..."
if [ -f ".env" ]; then
    if grep -q "AIzaSyB3mVMxyI7W2eADHwI_a6ITpVwnb0kccAE" .env; then
        echo "✅ API key configured"
    else
        echo "⚠️  API key might need updating in .env file"
    fi
else
    echo "⚠️  .env file not found (this shouldn't happen!)"
fi
echo ""

# All done!
echo "===================================================================="
echo "✅ SETUP COMPLETE!"
echo "===================================================================="
echo ""
echo "🚀 To start the application, run:"
echo ""
echo "   streamlit run app.py"
echo ""
echo "📚 Quick Reference:"
echo "   - README.md           : Full documentation"
echo "   - QUICKSTART.md       : Quick start guide"
echo "   - DEMO_WALKTHROUGH.md : Demo script for presentations"
echo "   - PROJECT_SUMMARY.md  : Project overview"
echo ""
echo "🎯 Recommended First Test:"
echo "   1. Select 'OpenCart Demo (E-commerce)'"
echo "   2. Choose 'Intelligent Test (AI-Driven)'"
echo "   3. Select 'E-commerce Flow Test'"
echo "   4. Click 'Run Test'"
echo "   5. Watch the magic! ✨"
echo ""
echo "===================================================================="
echo ""

# Ask if user wants to start the app now
read -p "Would you like to start the app now? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Starting Streamlit app..."
    echo "   Browser will open automatically at http://localhost:8501"
    echo "   Press Ctrl+C to stop the server"
    echo ""
    sleep 2
    streamlit run app.py
fi
