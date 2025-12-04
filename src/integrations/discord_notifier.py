from discord_webhook import DiscordWebhook, DiscordEmbed
import os
import logging

logger = logging.getLogger(__name__)

class DiscordNotifier:
    def __init__(self):
        self.webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

    def notify(self, items):
        """
        Send a notification to Discord for a list of items.
        """
        if not self.webhook_url:
            logger.warning("DISCORD_WEBHOOK_URL not set. Skipping notification.")
            return

        if not items:
            return

        webhook = DiscordWebhook(url=self.webhook_url)

        for item in items:
            embed = DiscordEmbed(
                title=item.get('title', 'No Title'),
                description=item.get('content', '')[:200] + "...",
                url=item.get('url', ''),
                color='03b2f8'
            )
            embed.set_footer(text=f"Source: {item.get('source', 'Unknown')}")
            embed.set_timestamp()
            webhook.add_embed(embed)

        try:
            response = webhook.execute()
            logger.info(f"Discord notification sent. Status: {response.status_code}")
        except Exception as e:
            logger.error(f"Failed to send Discord notification: {e}")
