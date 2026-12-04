import os
import pathlib

REVIEW = "One star: he sits in my sunbeam all day, calls it work, and still expects applause for opening cans."


def publish() -> str:
    sentence = " ".join(REVIEW.strip().split())
    out_dir = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
    return sentence


if __name__ == "__main__":
    print(publish())
