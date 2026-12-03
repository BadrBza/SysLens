
from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel


class CollectorResponse(BaseModel):
    success: bool
    function: str
    timestamp: datetime
    execution_time_ms: float
    data: dict[str, Any] | None = None
    error: str | None = None
