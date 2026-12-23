import pathlib, sys
from PIL import Image

def clean_image(path_str: str):
    src = pathlib.Path(path_str)
    if not src.exists():
        print(f"ERROR: File not found: {src}")
        sys.exit(1)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    # Clone clean neighboring patch right above bottom-right corner to remove subtle 4-point sparkle
    pw = max(80, int(w * 0.11))
    ph = max(80, int(h * 0.06))
    margin_r = int(w * 0.01)
    margin_b = int(h * 0.005)
    x1 = max(0, w - pw - margin_r)
    x2 = w - margin_r
    y_target1 = max(0, h - ph - margin_b)
    y_target2 = h - margin_b
    y_src1 = max(0, y_target1 - ph)
    y_src2 = y_target1
    patch = im.crop((x1, y_src1, x2, y_src2))
    im.paste(patch, (x1, y_target1))
    dst = src.with_name(src.stem + "_clean" + src.suffix)
    im.save(dst, quality=95)
    print(f"CLEANED: {dst}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/clean_watermark.py <image1> [image2 ...]")
        sys.exit(1)
    for arg in sys.argv[1:]:
        clean_image(arg)
