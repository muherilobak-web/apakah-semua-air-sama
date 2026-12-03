# Entri make.fun "Apakah semua air sama?" — airnya sama, manusianya yang membeda-bedakan.
# Program deterministik: menulis satu baris jawaban ke entry.txt, tanpa network,
# tanpa secret, tanpa dependensi eksternal.
import os

ENTRY = "Ya. Airnya sama, yang beda cuma label dan wadahnya—manusianya yang suka membeda-bedakan."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)
    with open(entry_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise RuntimeError("entry.txt read-back mismatch")

if __name__ == "__main__":
    main()
