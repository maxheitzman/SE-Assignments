#!/bin/bash

echo "Setting up Assignment 3 - AutoGen Studio"
echo "=========================================="

# Navigate to Assignment 3 directory
cd "$(dirname "$0")"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install required packages
echo "Installing AutoGen Studio and dependencies..."
pip install --upgrade pip
pip install autogenstudio pyautogen-agentchat pyautogen-ext[ollama]

# Create data directory
mkdir -p my-autogen-data

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Run: ./start_autogenstudio.sh"
echo "  2. Open http://127.0.0.1:8081 in your browser"
echo "  3. Follow the guide in WALKTHROUGH.md"
echo ""

