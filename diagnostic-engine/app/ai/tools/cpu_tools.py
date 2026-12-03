import ai
import asyncio
import logging
from datetime import datetime,timezone
from app.collectors.cpu import get_cpu_usage
from app.schemas.cpu import CpuMetrics

logger = logging.getLogger(__name__)

@ai.tool
async def get_cpu_metrics() -> CpuMetrics:  
    """Récupère l'utilisation actuelle du CPU et ses caractéristiques."""

    logger.info("get_cpu_metrics appelé")

    measurements = await asyncio.to_thread(get_cpu_usage)

    print(measurements)

    return CpuMetrics(
        sampled_at=datetime.now(timezone.utc),
        **measurements,
    )