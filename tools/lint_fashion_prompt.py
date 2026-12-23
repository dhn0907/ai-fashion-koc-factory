import pathlib, re, sys

BANNED_PATTERNS = [
    (r"\bcm\b", "Do not use 'cm' — describe proportions visually"),
    (r"\bmm\b", "Do not use 'mm' — describe proportions visually"),
    (r"\binch\b|\binches\b", "Do not use 'inch/inches'"),
    (r"\bcircle\b", "Avoid 'circle'"),
    (r"\bsilhouette\b", "Use 'fit' or 'profile' instead of 'silhouette'"),
    (r"\boverhead\b", "Avoid 'overhead'"),
    (r"\bring\b", "Avoid 'ring'"),
    (r"\bmelt(s|ing)?\b", "Use 'shifts/shifting' instead of 'melt/melting'"),
    (r"\bchoir\b", "Avoid 'choir'"),
    (r"\btripod\b", "BANNED: 'tripod' makes AI draw a visible tripod stand in frame! Use 'fixed eye-level camera'"),
    (r"\b(vietnamese|korean|chinese|american|us)\s+pop\b|\bk-pop\b|\bv-pop\b", "BANNED: triggers gibberish AI vocals! Use 'Strictly pure instrumental-only'"),
    (r"\bmorph(s|ing)?\b|seamlessly emerges", "BANNED: causes 2-color mixed outfit bug! Use 'Instant sharp hard cut right on the finger snap'"),
    (r"\b(no|not|never|zero|without|don't)\b", "Use 100% Positive Framing — remove negative words"),
    (r"black screen|white screen", "Avoid 'black screen / white screen'"),
]

def lint_file(path_str: str) -> bool:
    p = pathlib.Path(path_str)
    if not p.exists():
        print(f"ERROR: File not found: {p}")
        return False
    txt = p.read_text(encoding="utf-8")
    words = len(txt.split())
    errors = []
    if words > 600:
        errors.append(f"Word count {words} > 600 limit")
    for pat, msg in BANNED_PATTERNS:
        hits = re.findall(pat, txt, re.I)
        if hits:
            errors.append(f"Matched {hits}: {msg}")
    if "pure instrumental" not in txt.lower():
        errors.append("Missing 'pure instrumental' lock in Audio Design")
    if errors:
        print(f"FAIL | {p.name} | words: {words}")
        for e in errors:
            print(f"  - {e}")
        return False
    print(f"PASS | {p.name} | words: {words} | 0 errors")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/lint_fashion_prompt.py <prompt.txt>")
        sys.exit(1)
    ok = all(lint_file(arg) for arg in sys.argv[1:])
    sys.exit(0 if ok else 1)
