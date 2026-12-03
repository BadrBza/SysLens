import psutil


def get_disk_usage() -> dict:
    partitions: dict[str, dict] = {}

    for partition in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(partition.mountpoint)
        except (PermissionError, OSError):
            continue

        partitions[partition.device] = {
            "device": partition.device,
            "mountpoint": partition.mountpoint,
            "filesystem": partition.fstype,
            "total_bytes": usage.total,
            "used_bytes": usage.used,
            "free_bytes": usage.free,
            "usage_percent": usage.percent,
        }

    return {"partitions": partitions}


def get_disk_io() -> dict:
    io = psutil.disk_io_counters(perdisk=True)

    if io is None:
        raise RuntimeError("Impossible de récupérer les statistiques I/O")

    disks: dict[str, dict] = {}

    for disk_name, counters in io.items():
        disks[disk_name] = {
            "read_bytes": counters.read_bytes,
            "write_bytes": counters.write_bytes,
            "read_count": counters.read_count,
            "write_count": counters.write_count,
            "read_time_ms": counters.read_time,
            "write_time_ms": counters.write_time,
        }

    return {"disks": disks}


def get_disk_partitions() -> dict:
    partitions: dict[str, dict] = {}

    for partition in psutil.disk_partitions(all=True):
        partitions[partition.device] = {
            "device": partition.device,
            "mountpoint": partition.mountpoint,
            "filesystem": partition.fstype,
            "options": partition.opts,
        }

    return {"partitions": partitions}
