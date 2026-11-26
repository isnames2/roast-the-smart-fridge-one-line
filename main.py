import os
from pathlib import Path

LINE = "My fridge's door alarm screams if I stand here too long, as if the leftovers filed a noise complaint against me."
# 112 characters, within the 1-160 gate.

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
