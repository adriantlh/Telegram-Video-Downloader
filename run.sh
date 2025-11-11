#!/bin/bash

# Telegram YouTube Video Downloader Bot - Start Script

echo "Starting Telegram YouTube Video Downloader Bot..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "Error: .env file not found!"
    echo "Please copy .env.example to .env and configure your bot token:"
    echo "  cp .env.example .env"
    echo "  nano .env"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Start the application
echo "Starting FastAPI server..."
python main.py
