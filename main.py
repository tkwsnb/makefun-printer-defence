from pathlib import Path

DEFENCE_CLAIM = "I didn't jam your report on purpose"
DEFENCE_EXPLANATION = (
    "I read the first page, saw the deadline was yesterday, "
    "and fainted so you'd have someone else to blame."
)
TEXT = "; ".join((DEFENCE_CLAIM, DEFENCE_EXPLANATION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
