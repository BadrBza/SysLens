import psutil


def get_cpu_usage(sample_interval_seconds: float = 1.0) -> dict:
    """Retourne les mesures principales du processeur."""
    frequency = psutil.cpu_freq()

    return {
        "cpu_usage_percent": psutil.cpu_percent(
            interval=sample_interval_seconds
        ),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_processors": psutil.cpu_count(logical=True),
        "frequency_mhz": frequency.current if frequency else None,
    }


def get_cpu_per_core(sample_interval_seconds: float = 1.0) -> dict:
    """Retourne le pourcentage d'utilisation de chaque cœur logique."""
    return {
        "cores_usage_percent": psutil.cpu_percent(
            interval=sample_interval_seconds,
            percpu=True,
        )
    }
