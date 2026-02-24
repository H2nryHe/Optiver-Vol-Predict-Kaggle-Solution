"""
Minimal training entrypoint (skeleton).
This file is intentionally lightweight so the repo looks like a reproducible project
instead of a notebook dump.

You can expand this into your full pipeline (feature engineering, CV, model training).
"""
from __future__ import annotations
import argparse
from pathlib import Path

from .paths import INPUT_DIR, OUTPUT_DIR

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--train_csv", default=str(INPUT_DIR / "train.csv"))
    ap.add_argument("--out_dir", default=str(OUTPUT_DIR))
    args = ap.parse_args()

    train_path = Path(args.train_csv)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if not train_path.exists():
        raise FileNotFoundError(
            f"Cannot find training data at {train_path}. "
            "Download Kaggle data and place under input/ (see data/README.md)."
        )

    # TODO: implement training pipeline
    # Placeholder artifact to prove the script ran
    (out_dir / "RUN_OK.txt").write_text("Training script entrypoint is wired.\n")

if __name__ == "__main__":
    main()
