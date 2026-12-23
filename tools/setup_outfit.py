import pathlib, re, sys

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "outfit"

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "new-outfit"
    root = pathlib.Path(__file__).resolve().parent.parent
    outputs = root / "outputs"
    outputs.mkdir(parents=True, exist_ok=True)
    existing = [p.name for p in outputs.iterdir() if p.is_dir() and p.name.startswith("OUTFIT-")]
    nums = []
    for n in existing:
        m = re.match(r"OUTFIT-(\d+)", n)
        if m:
            nums.append(int(m.group(1)))
    next_num = max(nums, default=0) + 1
    folder = outputs / f"OUTFIT-{next_num:03d}_{slugify(name)}"
    for sub in ["01_product", "02_koc_keyframes", "03_prompts", "04_final_video"]:
        (folder / sub).mkdir(parents=True, exist_ok=True)
    print(f"CREATED: {folder}")

if __name__ == "__main__":
    main()
