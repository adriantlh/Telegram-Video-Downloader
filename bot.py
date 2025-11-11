"""Telegram bot message handler."""
import os
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes
from youtube_downloader import YouTubeDownloader
from config import settings


class TelegramBot:
    """Telegram bot for downloading YouTube videos."""

    def __init__(self):
        """Initialize the bot."""
        self.downloader = YouTubeDownloader(settings.download_path)
        self.application = Application.builder().token(settings.telegram_bot_token).build()
        self._setup_handlers()

    def _setup_handlers(self):
        """Set up message handlers."""
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(CommandHandler("help", self.help_command))
        self.application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message)
        )

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command."""
        welcome_message = (
            "Welcome to YouTube Video Downloader Bot!\n\n"
            "Send me a YouTube URL and I'll download the video for you.\n\n"
            "Use /help for more information."
        )
        await update.message.reply_text(welcome_message)

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command."""
        help_message = (
            "YouTube Video Downloader Bot\n\n"
            "How to use:\n"
            "1. Send me a YouTube video URL\n"
            "2. Wait for the download to complete\n"
            "3. Receive your video!\n\n"
            "Supported URLs:\n"
            "- youtube.com/watch?v=...\n"
            "- youtu.be/...\n"
            "- youtube.com/shorts/...\n\n"
            f"Max file size: {settings.max_file_size_mb}MB"
        )
        await update.message.reply_text(help_message)

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle incoming text messages."""
        message_text = update.message.text

        # Check if message contains a YouTube URL
        if not self.downloader.is_youtube_url(message_text):
            await update.message.reply_text(
                "Please send a valid YouTube URL.\n"
                "Example: https://youtube.com/watch?v=..."
            )
            return

        # Send processing message
        processing_msg = await update.message.reply_text(
            "Downloading your video... Please wait."
        )

        try:
            # Download the video
            result = await self.downloader.download_video(
                message_text, settings.max_file_size_mb
            )

            if result is None:
                await processing_msg.edit_text(
                    "Sorry, I couldn't download this video. "
                    "It might be too large or unavailable."
                )
                return

            file_path = result["file_path"]
            title = result["title"]

            # Check if file exists and get size
            if not os.path.exists(file_path):
                await processing_msg.edit_text("Download failed. File not found.")
                return

            file_size_mb = os.path.getsize(file_path) / (1024 * 1024)

            # Check if file is too large for Telegram (50MB limit)
            if file_size_mb > 50:
                await processing_msg.edit_text(
                    f"Sorry, the video is too large ({file_size_mb:.1f}MB). "
                    "Telegram has a 50MB file size limit."
                )
                self.downloader.cleanup_file(file_path)
                return

            # Send the video
            await processing_msg.edit_text("Uploading video...")

            with open(file_path, "rb") as video_file:
                await update.message.reply_video(
                    video=video_file,
                    caption=f"{title}",
                    supports_streaming=True,
                    read_timeout=300,
                    write_timeout=300,
                )

            # Delete processing message
            await processing_msg.delete()

            # Clean up the downloaded file
            self.downloader.cleanup_file(file_path)

        except Exception as e:
            error_message = f"An error occurred: {str(e)}"
            await processing_msg.edit_text(error_message)
            print(f"Error in handle_message: {e}")

    async def process_update(self, update_data: dict):
        """Process an update from Telegram webhook."""
        update = Update.de_json(update_data, self.application.bot)
        await self.application.process_update(update)

    async def initialize(self):
        """Initialize the bot application."""
        await self.application.initialize()

    async def shutdown(self):
        """Shutdown the bot application."""
        await self.application.shutdown()
