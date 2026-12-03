from datetime import datetime

from pydantic import BaseModel


class CpuMetrics(BaseModel):
    sampled_at: datetime
    cpu_usage_percent: float
    physical_cores: int | None = None
    logical_processors: int | None = None
    frequency_mhz: float | None = None


class CpuPerCoreMetrics(BaseModel):
    sampled_at: datetime
    cores_usage_percent: list[float]
