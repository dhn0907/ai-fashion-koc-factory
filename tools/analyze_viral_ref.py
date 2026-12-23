"""
Tự động tải (yt-dlp) và mổ xẻ video viral mẫu (JuneYaooo/rea-video + ffmpeg).
Hỗ trợ cả link (TikTok, Facebook Reels, YouTube Shorts) lẫn file .mp4 có sẵn trên máy.
"""
import argparse, os, pathlib, shutil, subprocess, sys

def find_tool(name: str, fallback_paths: list[str]) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for fp in fallback_paths:
        if pathlib.Path(fp).exists():
            return fp
    return None

def main():
    ap = argparse.ArgumentParser(description="Analyze a viral reference video using yt-dlp + ffmpeg + rea-video")
    ap.add_argument("source", help="Video URL (TikTok/FB Reels/Shorts) OR local .mp4 file path")
    ap.add_argument("--out", required=True, help="Output folder for downloaded video and rea-video report")
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    repo_root = pathlib.Path(__file__).resolve().parent.parent

    # Auto-detect tools (local repo .tools/, PATH, or existing Drive D factory)
    ffmpeg_bin_dir = None
    for cand in [
        repo_root / ".tools" / "ffmpeg" / "bin",
        pathlib.Path(r"D:\AI Agent\projects\01_video-affiliate-amazon\factory\tools\ffmpeg\ffmpeg-9.1-essentials_build\bin"),
    ]:
        if (cand / "ffmpeg.exe").exists():
            ffmpeg_bin_dir = str(cand)
            break
    if not ffmpeg_bin_dir and shutil.which("ffmpeg"):
        ffmpeg_bin_dir = str(pathlib.Path(shutil.which("ffmpeg")).parent)

    ytdlp = find_tool("yt-dlp", [
        str(repo_root / ".tools" / "yt-dlp.exe"),
        r"D:\AI Agent\projects\01_video-affiliate-amazon\factory\tools\yt-dlp.exe",
    ])
    rea_exe = find_tool("rea-video", [
        str(repo_root / ".tools" / "rea-video" / ".venv" / "Scripts" / "rea-video.exe"),
        r"D:\AI Agent\projects\01_video-affiliate-amazon\factory\tools\rea-video\.venv\Scripts\rea-video.exe",
    ])

    env = os.environ.copy()
    if ffmpeg_bin_dir:
        env["PATH"] = ffmpeg_bin_dir + os.pathsep + env.get("PATH", "")

    src = args.source.strip()
    if src.startswith("http://") or src.startswith("https://"):
        if not ytdlp:
            print("MISSING_TOOL: yt-dlp not found. Run `powershell -ExecutionPolicy Bypass -File tools/install_viral_tools.ps1` first.")
            sys.exit(2)
        video_path = out_dir / "viral_ref.mp4"
        cmd_dl = [ytdlp, "--write-info-json", "-o", str(out_dir / "viral_ref.%(ext)s"), src]
        print("Downloading viral reference:", src)
        subprocess.run(cmd_dl, check=True, env=env)
        mp4s = list(out_dir.glob("viral_ref.*"))
        video_candidates = [p for p in mp4s if p.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv")]
        if not video_candidates:
            print("ERROR: Download finished but no video file found.")
            sys.exit(1)
        video_path = video_candidates[0]
    else:
        video_path = pathlib.Path(src)
        if not video_path.exists():
            print(f"ERROR: Local video file not found: {video_path}")
            sys.exit(1)

    if not ffmpeg_bin_dir or not rea_exe:
        print("MISSING_TOOL: ffmpeg or rea-video not found. Run `powershell -ExecutionPolicy Bypass -File tools/install_viral_tools.ps1` first.")
        sys.exit(2)

    rea_out = out_dir / "rea_out"
    cmd_rea = [
        rea_exe, "--lang", "en", "decompose", str(video_path),
        "-o", str(rea_out),
        "--no-vlm", "--no-ocr", "--no-packaging", "--no-asr", "--no-speakers", "--no-stems",
    ]
    print("Running rea-video decompose...")
    subprocess.run(cmd_rea, check=True, env=env)

    print("ANALYSIS_COMPLETE:")
    print(f"  - Video     : {video_path}")
    print(f"  - Storyboard: {rea_out / 'storyboard.jpg'}")
    print(f"  - Sound/BPM : {rea_out / 'video' / 'sound.md'}")
    print(f"  - Report    : {rea_out / 'report.html'}")

if __name__ == "__main__":
    main()
