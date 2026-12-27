# Three dots, one deleted confession, one brave little "haha".
import os

UNSENT = "I love you,"
ACTUALLY_SENT = "haha"


def final_message() -> str:
    parts = [
        f"Those three dots were me writing '{UNSENT}' deleting it,",
        f"and settling for '{ACTUALLY_SENT}' — so please read the {ACTUALLY_SENT}",
        "as the draft it replaced.",
    ]
    return " ".join(parts)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as out:
        out.write(final_message().encode("utf-8"))


if __name__ == "__main__":
    main()
