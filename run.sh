#!/bin/bash

# Smart Video Learning Tool - Run Script
# This script helps you start the application easily

echo "=================================="
echo "Smart Video Learning Tool"
echo "=================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if [ ! -f "venv/bin/flask" ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
    echo "✓ Dependencies installed"
    echo ""
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "❗ IMPORTANT: Please edit .env file and add your OpenAI API key!"
    echo "Get your API key from: https://platform.openai.com/api-keys"
    echo ""
    read -p "Press Enter after you've added your API key to .env..."
fi

# Check if OpenAI API key is set
if grep -q "your_openai_api_key_here" .env; then
    echo ""
    echo "❗ ERROR: OpenAI API key not configured!"
    echo "Please edit .env file and replace 'your_openai_api_key_here' with your actual API key"
    echo ""
    exit 1
fi

# Start the application
echo ""
echo "🚀 Starting application..."
echo "=================================="
echo ""
python app.py
