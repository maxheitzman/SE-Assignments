#!/bin/bash

# Start AutoGen Studio script for Assignment 2

echo "Starting AutoGen Studio for Assignment 2..."
echo "================================================================"

# Navigate to the Assignment 2 directory
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if autogenstudio is installed
if ! command -v autogenstudio &> /dev/null; then
    echo "Error: autogenstudio not found. Please run setup.sh first."
    exit 1
fi

echo "AutoGen Studio is starting..."
echo ""
echo "Once started, open http://127.0.0.1:8081 in your browser"
echo ""
echo "To stop the server, press Ctrl+C"
echo ""

# Create data directory if it doesn't exist
mkdir -p my-autogen-data

# Start autogenstudio
autogenstudio ui --appdir my-autogen-data

