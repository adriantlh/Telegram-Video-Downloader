# Telegram YouTube Video Downloader Bot

A Telegram bot built with Python FastAPI that downloads YouTube videos when a URL is sent to it.

## Features

- Download YouTube videos by sending URLs
- Built with FastAPI for high performance
- Supports webhook and polling modes
- Automatic file cleanup after sending
- File size validation (max 50MB for Telegram)
- Support for various YouTube URL formats

## Requirements

- Python 3.8+
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Telegram-Video-Downloader
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file from the example:
```bash
cp .env.example .env
```

5. Edit `.env` and add your Telegram Bot Token:
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

## Configuration

Edit the `.env` file to configure the bot:

- `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather (required)
- `WEBHOOK_URL`: Your public domain for webhooks (optional)
- `WEBHOOK_PATH`: Path for webhook endpoint (default: /webhook)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)
- `DOWNLOAD_PATH`: Path to store temporary downloads (default: ./downloads)
- `MAX_FILE_SIZE_MB`: Maximum file size in MB (default: 50)

## Usage

### Running with Polling (Local Development)

For local development, you can run the bot without webhooks:

1. Leave `WEBHOOK_URL` empty in `.env`
2. Run the application:
```bash
python main.py
```

The bot will start and listen for messages.

### Running with Webhooks (Production)

For production deployment with webhooks:

1. Set `WEBHOOK_URL` in `.env` to your public domain:
```env
WEBHOOK_URL=https://your-domain.com
```

2. Run the application:
```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

3. Make sure your server is publicly accessible and has HTTPS enabled

## Bot Commands

- `/start` - Start the bot and see welcome message
- `/help` - Display help information

## How to Use

1. Start a chat with your bot on Telegram
2. Send a YouTube video URL (supports various formats):
   - `https://youtube.com/watch?v=VIDEO_ID`
   - `https://youtu.be/VIDEO_ID`
   - `https://youtube.com/shorts/VIDEO_ID`
3. Wait for the bot to download and send the video

## Project Structure

```
Telegram-Video-Downloader/
├── main.py                 # FastAPI application
├── bot.py                  # Telegram bot message handler
├── youtube_downloader.py   # YouTube download logic
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment file
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Deployment

### Docker Deployment (Optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t telegram-youtube-bot .
docker run -p 8000:8000 --env-file .env telegram-youtube-bot
```

### Cloud Deployment

The bot can be deployed to various cloud platforms:

- **Railway**: Connect your GitHub repo and deploy
- **Heroku**: Use the Heroku CLI to deploy
- **DigitalOcean**: Deploy on a droplet or App Platform
- **AWS/GCP/Azure**: Deploy on any cloud VM or container service

Make sure to:
1. Set environment variables in your platform
2. Enable HTTPS for webhook support
3. Open the required port (usually 8000)

## Troubleshooting

### Bot not responding
- Check if your bot token is correct
- Verify the bot is running without errors
- Check webhook is set correctly (if using webhooks)

### Download fails
- Verify the YouTube URL is valid
- Check if the video is available in your region
- Ensure the video file size is under 50MB

### Webhook not working
- Ensure your server has HTTPS enabled
- Verify the webhook URL is publicly accessible
- Check firewall settings

## Limitations

- Maximum file size: 50MB (Telegram API limitation)
- Download speed depends on your server's internet connection
- Some videos may be restricted or unavailable

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Security Note

Never commit your `.env` file or expose your bot token publicly.
