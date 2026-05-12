import subprocess
import os

from dotenv import load_dotenv

load_dotenv()

CONTAINER_NAME = os.getenv("CONTAINER_NAME")


IMPORTANT_PATTERNS = [
    "ERROR",
    "CRITICAL",
    "WARNING",
    "request_failed",
    "high_latency",
    "cpu_spike",
    "memory_leak",
    "Traceback",
    "Exception",
    "500",
]


def is_important_log(log):

    for pattern in IMPORTANT_PATTERNS:

        if pattern.lower() in log.lower():
            return True

    return False


def stream_logs():

    process = subprocess.Popen(
        ["sudo", "docker", "logs", "-f", CONTAINER_NAME],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    for line in process.stdout:

        cleaned = line.strip()

        if cleaned and is_important_log(cleaned):

            yield cleaned
