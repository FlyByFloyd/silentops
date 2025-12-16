from pathlib import Path
from datetime import datetime

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "silentops.log"


def log(message: str) -> None:
    """Append a timestamped message to logs/silentops.log and print it."""
    LOG_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{timestamp} | {message}"

    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)
