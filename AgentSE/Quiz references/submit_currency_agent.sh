#!/bin/bash
# Currency Agent Submission Script
# Created by: Max Heitzman

echo "Creating currency agent submission zip file..."

# Go to the AgentSE directory
cd "$(dirname "$0")"

# Create zip file with only currency_agent folder, excluding cache files
zip -r currency_agent_submission.zip currency_agent/ -x "*/__pycache__/*" "*.pyc" "*.pyo"

echo "✅ Created currency_agent_submission.zip"
echo "📁 Contents:"
unzip -l currency_agent_submission.zip

echo ""
echo "🚀 Ready to submit! Upload currency_agent_submission.zip to Canvas."
echo "📋 Don't forget to include:"
echo "   1. The zipped file (currency_agent_submission.zip)"
echo "   2. Short description (README.md is included)"
echo "   3. Screenshot showing execution with your name"
