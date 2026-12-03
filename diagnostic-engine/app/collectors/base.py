
from datetime import datetime, timezone
from time import perf_counter
from typing import Any, Callable

from schemas.collector import CollectorResponse


def execute_collector(
    function_name: str,
    collector: Callable,
    *args,
    **kwargs
) -> CollectorResponse:

    start = perf_counter()

    try:
        data = collector(*args, **kwargs)

        return CollectorResponse(
            success=True,
            function=function_name,
            timestamp=datetime.now(timezone.utc),
            execution_time_ms=round(
                (perf_counter() - start) * 1000, 2
            ),
            data=data,
            error=None
        )

    except Exception as exc:
        return CollectorResponse(
            success=False,
            function=function_name,
            timestamp=datetime.now(timezone.utc),
            execution_time_ms=round(
                (perf_counter() - start) * 1000, 2
            ),
            data=None,
            error=str(exc)
        )
