from datetime import datetime, timedelta
from silentops.logger import log


class AlertManager:
    """
    Prevents alert spam by enforcing a cooldown period between alerts
    of the same type.
    """

    def __init__(self, cooldown_minutes: int = 60):
        self.cooldown = timedelta(minutes=cooldown_minutes)
        self.last_sent = {}  # key -> datetime

    def warn(self, key: str, message: str) -> None:
        now = datetime.now()
        last = self.last_sent.get(key)

        if last is not None and (now - last) < self.cooldown:
            # Too soon to alert again
            return

        self.last_sent[key] = now
        log(f"ALERT | {message}")
