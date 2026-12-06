"""Machine-written warning label for humans, one sentence only."""

from pathlib import Path

LABEL = (
    "WARNING: This human will skip the backup, ignore three alerts, "
    "and call the outage 'sudden' — keep away from production servers."
)
GATE = 200


def main() -> None:
    if "\n" in LABEL or len(LABEL) > GATE or not LABEL.startswith("WARNING:"):
        raise ValueError("label breaks the gate or loses its warning voice")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
