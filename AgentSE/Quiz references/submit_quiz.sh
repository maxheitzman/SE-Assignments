#!/bin/bash
# Quiz submission script
# This creates a clean zip file with just the quiz1 folder (no .venv or other files)

echo "Creating quiz submission zip file..."

# Go to the AgentSE directory
cd "$(dirname "$0")"

# Create zip file with only quiz1 folder, excluding cache files
zip -r quiz1_submission.zip quiz1/ -x "*/__pycache__/*" "*.pyc" "*.pyo"

echo "✅ Created quiz1_submission.zip"
echo "📁 Contents:"
unzip -l quiz1_submission.zip

echo ""
echo "🚀 Ready to submit! Upload quiz1_submission.zip to Canvas."
