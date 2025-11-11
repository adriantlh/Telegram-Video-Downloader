"""FastAPI application for Telegram YouTube Downloader Bot."""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
from bot import TelegramBot
from config import settings


# Global bot instance
bot: TelegramBot = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown."""
    global bot

    # Startup
    bot = TelegramBot()
    await bot.initialize()

    # Set webhook if URL is provided
    if settings.webhook_url:
        webhook_full_url = f"{settings.webhook_url}{settings.webhook_path}"
        await bot.application.bot.set_webhook(webhook_full_url)
        print(f"Webhook set to: {webhook_full_url}")
    else:
        print("Running in polling mode (no webhook URL provided)")

    yield

    # Shutdown
    if bot:
        # Remove webhook
        if settings.webhook_url:
            await bot.application.bot.delete_webhook()
        await bot.shutdown()


# Create FastAPI app
app = FastAPI(
    title="Telegram YouTube Downloader Bot",
    description="A Telegram bot that downloads YouTube videos",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Telegram YouTube Downloader Bot is running!",
        "status": "active",
    }


@app.post(settings.webhook_path)
async def webhook(request: Request):
    """Handle incoming Telegram updates via webhook."""
    try:
        update_data = await request.json()
        await bot.process_update(update_data)
        return Response(status_code=200)
    except Exception as e:
        print(f"Error processing webhook: {e}")
        return Response(status_code=500)


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=True,
    )
