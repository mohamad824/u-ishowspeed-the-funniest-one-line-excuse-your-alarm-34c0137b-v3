from pathlib import Path

ENTRY = "I'm sorry, I let you oversleep: I made a truce with the snooze button, six taps, one dream, and the sunrise has hired a lawyer."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()