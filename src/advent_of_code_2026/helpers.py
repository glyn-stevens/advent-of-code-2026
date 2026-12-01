from pathlib import Path


def load_input(name: str) -> list[str]:
    with open(
        Path(__file__).parent.parent.parent / "data" / "inputs" / f"{name}.txt"
    ) as f:
        return f.readlines()
