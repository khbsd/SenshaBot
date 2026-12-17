import discord

LOG_NOTE_CHANNEL_ID: int = 1268278067751686278


class LogNote():
    def __init__(self, client_instance: ModerationBot) -> None:
        self.client = client_instance
        self.channel = self.client.get_channel(LOG_NOTE_CHANNEL_ID)
        pass

    def is_log_command(msg: str) -> None:
        pass