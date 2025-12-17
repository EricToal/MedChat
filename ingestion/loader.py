import os, glob

def load_raw_docs() -> list[str]:
    """
    Load seed documents for the vector store:
    1) Built-in sample snippets (fallback)
    2) config/Medical_Device_IFU_References.txt (your file)
    3) Any additional .txt under docs/
    """
    docs: list[str] = [
        "Battery replacement: open the back cover, remove old batteries, install two AAA batteries, "
        "aligning polarity with the markings.",
        "Cleaning: wipe the probe and housing with isopropyl alcohol swabs. Do not immerse the device in liquid. "
        "Air-dry before use.",
        "Safety notes: This device is for routine monitoring only and is not a substitute for professional diagnosis "
        "or treatment. Seek medical care if readings are abnormal or symptoms occur.",
        "Storage: avoid direct sunlight and heat; store in a dry place at 5–35°C with relative humidity under 80%."
    ]

    # 1) Your consolidated IFU references (preferred source)
    os.makedirs("config", exist_ok=True)
    ifu_path = os.path.join("config", "Medical_Device_IFU_References.txt")
    if os.path.exists(ifu_path):
        try:
            with open(ifu_path, "r", encoding="utf-8") as f:
                txt = f.read().strip()
                if txt:
                    docs.append(txt)
        except Exception:
            pass  # keep going even if the file is unreadable

    # 2) Any extra .txt files you drop into docs/
    os.makedirs("docs", exist_ok=True)
    for p in glob.glob(os.path.join("docs", "*.txt")):
        try:
            with open(p, "r", encoding="utf-8") as f:
                txt = f.read().strip()
                if txt:
                    docs.append(txt)
        except Exception:
            pass

    return docs
