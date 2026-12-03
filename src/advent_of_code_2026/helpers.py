import os
from pathlib import Path

from dotenv import load_dotenv
from httpx import Client

SESSION_ENV_VAR = "SESSION_TOKEN"


def load_input(name: str) -> list[str]:
    with open(
        Path(__file__).parent.parent.parent / "data" / "inputs" / f"{name}.txt"
    ) as f:
        return f.readlines()


def fetch_input(day: int) -> list[str]:
    load_dotenv()
    session_token = os.getenv(SESSION_ENV_VAR)
    if not session_token:
        raise ValueError(
            f"Set env var called {SESSION_ENV_VAR} to your AoC session token"
        )
    headers = {"Cookie": "session=" + session_token}
    client = Client(headers=headers)
    url = f"https://adventofcode.com/2026/day/{day}/input"
    response = client.get(url)
    response.raise_for_status()
    return response.text.splitlines()
