"""
Tiện ích tùy chọn: Tự động gọi Gemini Image API để tạo 2 ảnh khóa KOC (After & Before)
dành cho người dùng chạy Repo trên Orca / Claude Code (không có sẵn nút vẽ ảnh tích hợp).
Cài đặt: pip install google-genai pillow python-dotenv
"""
import argparse, os, pathlib, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", required=True, help="Path to product image")
    ap.add_argument("--koc-desc", default="petite 23-year-old Vietnamese woman, warm natural everyday beauty", help="KOC description")
    ap.add_argument("--outfit-desc", required=True, help="Detailed outfit description")
    ap.add_argument("--out-dir", required=True, help="Output folder for 02_koc_before.jpg and 03_koc_after.jpg")
    ap.add_argument("--model", default="gemini-2.5-flash-image", help="Gemini image generation model")
    args = ap.parse_args()

    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: Missing GEMINI_API_KEY in .env or environment variables.")
        sys.exit(1)

    try:
        from google import genai
        from google.genai import types
        from PIL import Image
    except ImportError:
        print("ERROR: Run `pip install google-genai pillow` first.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prod_img = Image.open(args.product)

    after_prompt = (
        f"Create an ultra-realistic candid 9:16 vertical iPhone photo of a {args.koc_desc} "
        f"standing in a bright warm modern apartment hallway (cream walls, wooden doors, tall potted green plant "
        f"in a woven basket, slim wooden entryway cabinet with handbag, minimal framed art, natural daylight), "
        f"wearing the EXACT outfit from the attached product photo: {args.outfit_desc}. "
        f"Natural everyday skin texture, realistic 5-finger hands, relaxed slight smile, eye-level mid-thigh framing."
    )
    resp1 = client.models.generate_content(
        model=args.model,
        contents=[after_prompt, prod_img],
        config=types.GenerateContentConfig(response_modalities=["IMAGE"]),
    )
    after_path = out_dir / "03_koc_after.jpg"
    for part in resp1.candidates[0].content.parts:
        if part.inline_data:
            after_path.write_bytes(part.inline_data.data)
            break
    print(f"GENERATED AFTER: {after_path}")

    after_img = Image.open(after_path)
    before_prompt = (
        f"Using the EXACT same woman, exact same face, exact same apartment hallway background, decor, lighting, "
        f"and camera angle from the first reference photo: change ONLY her outfit to a simple white ribbed tank top "
        f"and medium-wash blue jeans, natural wavy hair down, smiling warmly while cradling a neat folded stack of "
        f"the exact outfit from the product photo ({args.outfit_desc}) securely in her arms."
    )
    resp2 = client.models.generate_content(
        model=args.model,
        contents=[before_prompt, after_img, prod_img],
        config=types.GenerateContentConfig(response_modalities=["IMAGE"]),
    )
    before_path = out_dir / "02_koc_before.jpg"
    for part in resp2.candidates[0].content.parts:
        if part.inline_data:
            before_path.write_bytes(part.inline_data.data)
            break
    print(f"GENERATED BEFORE: {before_path}")

if __name__ == "__main__":
    main()
