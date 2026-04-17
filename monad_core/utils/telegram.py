"""
Telegram notifications - Alert system.
"""

import aiohttp
import os
from typing import Optional
from monad_core.utils.logging import get_logger

logger = get_logger(__name__)


class TelegramNotifier:
    """Telegram notification system."""

    def __init__(self):
        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")
        self.enabled = bool(self.bot_token and self.chat_id)

    async def send_message(self, message: str, parse_mode: Optional[str] = None):
        """Send a message via Telegram."""
        if not self.enabled:
            logger.warning("Telegram not configured, skipping notification")
            return

        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"

        payload = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": parse_mode
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload) as response:
                    if response.status == 200:
                        logger.info("Telegram message sent successfully")
                    else:
                        logger.error(f"Failed to send Telegram message: {response.status}")
        except Exception as e:
            logger.error(f"Error sending Telegram message: {e}")

    async def send_alert(self, title: str, details: str, level: str = "info"):
        """Send a formatted alert."""
        emoji_map = {
            "info": "ℹ️",
            "warning": "⚠️",
            "error": "🚨",
            "success": "✅"
        }

        emoji = emoji_map.get(level, "ℹ️")
        message = f"{emoji} *{title}*\n\n{details}"

        await self.send_message(message, parse_mode="Markdown")

    async def send_trade_alert(self, decision: dict):
        """Send trade decision alert."""
        action = decision.get("action", "UNKNOWN")
        symbol = decision.get("symbol", "N/A")
        confidence = decision.get("confidence", 0)

        title = f"Trade Decision: {action}"
        details = f"Symbol: {symbol}\nConfidence: {confidence:.2f}\nReasoning: {decision.get('reasoning', 'N/A')}"

        level = "success" if confidence > 0.7 else "warning"
        await self.send_alert(title, details, level)