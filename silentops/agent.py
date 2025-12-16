import time
from silentops.logger import log
from silentops.monitor import (
    get_disk_usage_percent,
    get_cpu_usage_percent,
    get_ram_usage_percent,
    is_internet_up,
    backup_exists,
)
from silentops.alerts import AlertManager


def run(
    interval_seconds: int = 30,
    drive: str = "C:\\",
    backup_path: str = r"C:\Backups",
    disk_warn_at: float = 90.0,
    cpu_warn_at: float = 90.0,
    ram_warn_at: float = 90.0,
) -> None:
    # Startup summary (important for log clarity)
    log("SilentOps v1 starting")
    log(f"Interval: {interval_seconds}s")
    log(f"Drive: {drive}")
    log(f"Backup path: {backup_path}")
    log(f"Disk warn threshold: {disk_warn_at}%")
    log(f"CPU warn threshold: {cpu_warn_at}%")
    log(f"RAM warn threshold: {ram_warn_at}%")
    log("----")

    alerts = AlertManager(cooldown_minutes=60)

    try:
        while True:
            # Disk
            disk_used = get_disk_usage_percent(drive)
            log(f"Disk usage on {drive}: {disk_used:.1f}% used")
            if disk_used >= disk_warn_at:
                alerts.warn(
                    key="disk_high",
                    message=f"Disk usage is high on {drive} ({disk_used:.1f}% used).",
                )

            # CPU
            cpu_used = get_cpu_usage_percent()
            log(f"CPU usage: {cpu_used:.1f}%")
            if cpu_used >= cpu_warn_at:
                alerts.warn(
                    key="cpu_high",
                    message=f"CPU usage is high ({cpu_used:.1f}%).",
                )

            # RAM
            ram_used = get_ram_usage_percent()
            log(f"RAM usage: {ram_used:.1f}%")
            if ram_used >= ram_warn_at:
                alerts.warn(
                    key="ram_high",
                    message=f"RAM usage is high ({ram_used:.1f}%).",
                )

            # Internet
            internet_up = is_internet_up()
            log(f"Internet: {'UP' if internet_up else 'DOWN'}")
            if not internet_up:
                alerts.warn(
                    key="internet_down",
                    message="Internet appears to be down (ping failed).",
                )

            # Backup presence
            has_backup = backup_exists(backup_path)
            log(f"Backup path: {'OK' if has_backup else 'MISSING'} ({backup_path})")
            if not has_backup:
                alerts.warn(
                    key="backup_missing",
                    message=f"Backup path is missing: {backup_path}",
                )

            log("----")
            time.sleep(interval_seconds)

    except KeyboardInterrupt:
        log("SilentOps stopped by user (Ctrl+C).")


if __name__ == "__main__":
    run()
