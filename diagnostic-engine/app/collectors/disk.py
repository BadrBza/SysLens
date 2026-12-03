
import psutil

from collectors.base import execute_collector


def get_disk_usage():
    def collect():
        partitions: dict[str, dict] = {}

        for partition in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(partition.mountpoint)

                partitions[partition.device] = {
                    "device": partition.device,
                    "mountpoint": partition.mountpoint,
                    "filesystem": partition.fstype,
                    "total_bytes": usage.total,
                    "used_bytes": usage.used,
                    "free_bytes": usage.free,
                    "usage_percent": usage.percent
                }

            except (PermissionError, OSError):
                continue

        return {
            "partitions": partitions
        }

    return execute_collector("get_disk_usage", collect)


def get_disk_io():
    def collect():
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
                "write_time_ms": counters.write_time
            }

        return {
            "disks": disks
        }

    return execute_collector("get_disk_io", collect)


def get_disk_partitions():
    def collect():
        partitions: dict[str, str] = {}

        
        for partition in psutil.disk_partitions(all=True):
            print(f"Partition: {partition.device}, Mountpoint: {partition.mountpoint}, Filesystem: {partition.fstype}, Options: {partition.opts}")
            partitions[partition.device] = {
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "filesystem": partition.fstype,
                "options": partition.opts
            }

        return {
            "partitions": partitions
        }

    return execute_collector("get_disk_partitions", collect)
