#!/bin/bash

# Smart Idea Generator - Linux/macOS Startup Script

echo ""
echo "========================================"
echo "  Smart Idea Generator - Startup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/upgrade requirements
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1

# Start the Flask app
echo ""
echo "========================================"
echo "  Starting Flask Server..."
echo "========================================"
echo ""
echo "Opening application at: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

if command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:5000
elif command -v open &> /dev/null; then
    open http://localhost:5000
fi

python app.py
