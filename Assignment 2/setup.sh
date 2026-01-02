#!/bin/bash

# Setup script for Assignment 2 - Movie Ticket Booking System

echo "Setting up Assignment 2 - Online Movie Ticket Booking System..."
echo "================================================================"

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
echo "================================================================"
echo "Setup complete!"
echo "================================================================"
echo ""
echo "To start AutoGen Studio:"
echo "1. Run: ./start_autogenstudio.sh"
echo "2. Open http://127.0.0.1:8081 in your browser"
echo "3. Import movie_ticket_team.json in Team Builder"
echo ""
echo "See README.md for detailed instructions."

