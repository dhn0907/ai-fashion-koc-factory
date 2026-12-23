<#
.SYNOPSIS
    Cài đặt 1-click trọn bộ 3 công cụ mổ xẻ video viral (yt-dlp + ffmpeg + JuneYaooo/rea-video)
    vào ngay thư mục ẩn `.tools/` bên trong Repo (sạch máy, không đụng ổ C).
#>
$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$ToolsDir = Join-Path $RepoRoot ".tools"
New-Item -ItemType Directory -Force -Path $ToolsDir | Out-Null

Write-Host "=== 1/3. Tai yt-dlp.exe ===" -ForegroundColor Cyan
$ytdlp = Join-Path $ToolsDir "yt-dlp.exe"
if (-not (Test-Path $ytdlp)) {
    curl.exe -L --silent --show-error "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe" -o $ytdlp
}
Write-Host "OK: $ytdlp" -ForegroundColor Green

Write-Host "=== 2/3. Tai FFmpeg portable ===" -ForegroundColor Cyan
$ffDir = Join-Path $ToolsDir "ffmpeg"
if (-not (Test-Path (Join-Path $ffDir "bin\ffmpeg.exe"))) {
    $zip = Join-Path $ToolsDir "ffmpeg.zip"
    curl.exe -L --silent --show-error "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip" -o $zip
    $tmp = Join-Path $ToolsDir "ffmpeg_tmp"
    Expand-Archive -Path $zip -DestinationPath $tmp -Force
    Remove-Item $zip -Force
    $inner = Get-ChildItem $tmp -Directory | Select-Object -First 1
    Move-Item $inner.FullName $ffDir -Force
    Remove-Item $tmp -Recurse -Force
}
Write-Host "OK: $ffDir\bin\ffmpeg.exe" -ForegroundColor Green

Write-Host "=== 3/3. Cai JuneYaooo/rea-video (0 dong) ===" -ForegroundColor Cyan
$reaDir = Join-Path $ToolsDir "rea-video"
if (-not (Test-Path $reaDir)) {
    git clone --depth 1 "https://github.com/JuneYaooo/rea-video.git" $reaDir
}
Push-Location $reaDir
if (-not (Test-Path ".venv")) {
    python -m venv .venv
}
& ".\.venv\Scripts\pip.exe" install -e .
Pop-Location

Write-Host ""
Write-Host "HOAN TAT CAI DAT 3 CONG CU MO XE VIDEO VIRAL!" -ForegroundColor Green
Write-Host "Tu gio ban cu gui link TikTok / FB Reels, AI se tu chay `tools/analyze_viral_ref.py`!" -ForegroundColor Yellow
