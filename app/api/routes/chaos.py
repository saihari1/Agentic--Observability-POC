import asyncio
import time
import os

from fastapi import APIRouter
from loguru import logger

router = APIRouter()


@router.get("/chaos/error")
async def generate_error():

    logger.error({
        "event": "database_failure",
        "severity": "critical",
        "message": "Database connection timeout"
    })

    raise Exception("Database connection timeout")


@router.get("/chaos/latency")
async def generate_latency():

    logger.warning({
        "event": "high_latency",
        "severity": "warning",
        "message": "Artificial latency injected"
    })

    await asyncio.sleep(15)

    return {"status": "slow response simulated"}


@router.get("/chaos/cpu")
async def cpu_spike():

    logger.critical({
        "event": "cpu_spike",
        "severity": "critical",
        "message": "Artificial CPU spike generated"
    })

    start = time.time()

    while time.time() - start < 20:
        pass

    return {"status": "cpu spike completed"}


@router.get("/chaos/memory")
async def memory_spike():

    logger.critical({
        "event": "memory_leak",
        "severity": "critical",
        "message": "Artificial memory spike generated"
    })

    data = []

    for _ in range(50000):
        data.append(os.urandom(1024))

    return {"status": "memory spike simulated"}
