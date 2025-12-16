import shutil
import subprocess


def _run_powershell(command: str) -> str:
    """
    Run a PowerShell command and return stdout (stripped).
    """
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


def get_disk_usage_percent(drive: str = "C:\\") -> float:
    total, used, free = shutil.disk_usage(drive)
    return (used / total) * 100.0


def get_cpu_usage_percent() -> float:
    """
    Returns current total CPU usage percentage using PowerShell Get-Counter.
    """
    # Gets the cooked value for total CPU usage
    cmd = r"(Get-Counter '\Processor(_Total)\% Processor Time').CounterSamples[0].CookedValue"
    out = _run_powershell(cmd)

    try:
        return float(out)
    except ValueError:
        raise RuntimeError(f"Could not parse CPU usage from output: {out!r}")


def get_ram_usage_percent() -> float:
    """
    Returns RAM usage percentage using PowerShell.
    Calculates: used = total - free
    """
    # TotalVisibleMemorySize and FreePhysicalMemory are in KB
    total_cmd = r"(Get-CimInstance Win32_OperatingSystem).TotalVisibleMemorySize"
    free_cmd = r"(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory"

    total_kb_str = _run_powershell(total_cmd)
    free_kb_str = _run_powershell(free_cmd)

    try:
        total_kb = float(total_kb_str)
        free_kb = float(free_kb_str)
    except ValueError:
        raise RuntimeError(
            f"Could not parse RAM values. total={total_kb_str!r}, free={free_kb_str!r}"
        )

    used_kb = total_kb - free_kb
    return (used_kb / total_kb) * 100.0
def is_internet_up(host: str = "1.1.1.1") -> bool:
    """
    Returns True if we can ping a known host once, otherwise False.
    Uses Windows ping (built-in).
    """
    result = subprocess.run(
        ["ping", "-n", "1", "-w", "1000", host],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0
from pathlib import Path


def backup_exists(path: str) -> bool:
    """
    Returns True if a backup file/folder exists at the given path.
    """
    return Path(path).exists()
