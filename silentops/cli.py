import argparse
from silentops.agent import run


def main() -> None:
    parser = argparse.ArgumentParser(
        description="SilentOps v1 - quiet local system monitoring agent"
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=30,
        help="Seconds between checks (default: 30)",
    )
    parser.add_argument(
        "--drive",
        default="C:\\",
        help="Drive to check disk usage on (default: C:\\)",
    )
    parser.add_argument(
        "--backup-path",
        default=r"C:\Backups",
        help=r"Backup path that must exist (default: C:\Backups)",
    )

    parser.add_argument(
        "--disk-warn",
        type=float,
        default=90.0,
        help="Disk usage warning threshold percent (default: 90)",
    )
    parser.add_argument(
        "--cpu-warn",
        type=float,
        default=90.0,
        help="CPU usage warning threshold percent (default: 90)",
    )
    parser.add_argument(
        "--ram-warn",
        type=float,
        default=90.0,
        help="RAM usage warning threshold percent (default: 90)",
    )

    args = parser.parse_args()

    run(
        interval_seconds=args.interval,
        drive=args.drive,
        backup_path=args.backup_path,
        disk_warn_at=args.disk_warn,
        cpu_warn_at=args.cpu_warn,
        ram_warn_at=args.ram_warn,
    )


if __name__ == "__main__":
    main()
