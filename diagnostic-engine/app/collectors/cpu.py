
import psutil

from collectors.base import execute_collector


def _get_cpu_usage():
    return {
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "cores": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(logical=True),
        "frequency_mhz": (
            psutil.cpu_freq().current
            if psutil.cpu_freq()
            else None
        )
    }


def get_cpu_usage():
    return execute_collector(
        "get_cpu_usage",
        _get_cpu_usage
    )


def get_cpu_per_core():
    return execute_collector(
        "get_cpu_per_core",
        lambda: {
            "cores_usage": psutil.cpu_percent(
                interval=1,
                percpu=True
            )
        }
    )
