#!/bin/bash

# Setup script for Quiz 7 - Multi-Agent Team

echo "Setting up Quiz 7 Multi-Agent Team..."

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "Error: Ollama is not installed. Please install it from https://ollama.com"
    exit 1
fi

# Check if llama3.2 model is available
if ! ollama list | grep -q "llama3.2"; then
    echo "llama3.2 model not found. Pulling model..."
    ollama pull llama3.2
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade pip
pip install --upgrade pip

# Install required packages
echo "Installing required packages..."
pip install 'pyautogen[autogenstudio]' || pip install 'pyautogen'
pip install 'autogen-ext[ollama]'

echo ""
echo "Setup complete!"
echo ""
echo "To start AutoGen Studio:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Start AutoGen Studio: autogenstudio ui --appdir my-autogen-data"
echo "3. Open http://127.0.0.1:8081 in your browser"
echo ""
echo "See README.md for detailed instructions."
