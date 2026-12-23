---
name: ai-fashion-koc-factory
description: Tự động hóa toàn bộ quy trình làm video AI KOC mặc thử quần áo 15 giây (từ 1 ảnh sản phẩm -> tạo KOC ảo như người thật Before/After -> xóa watermark -> chọn kịch bản tốt nhất -> xuất Prompt 15s chuẩn Google Flow 0 lỗi Linter -> xuất Word Caption/Hook -> chấm QC 5 chốt).
---

# Skill: AI Fashion KOC Factory (15s Viral Try-On)

Kích hoạt skill này mỗi khi người dùng gửi ảnh quần áo và muốn tạo video review/mặc thử KOC ảo.
Đọc và tuân thủ đầy đủ **5 bước tự động** trong `AGENTS.md`, kết hợp:
- `rules/TU_DUY_VIRAL_THOI_TRANG.md` (Tư duy 1.7s, 5 nhịp Peak-End, LF8, Cunningham Law, Luật 3 chi tiết)
- `rules/4_KHUON_KICH_BAN.md` (4 khuôn thời trang chống lỗi AI + hỗ trợ Flow / Muse 2.0 / Kling)
- `rules/SO_DEN_THOI_TRANG.md` (Sổ đen lỗi cấm tái phạm)
- `rules/KHUON_VANG_PROMPT_15S.md` (Khuôn vàng prompt 10/10 đã kiểm chứng)
- `rules/CHECKLIST_QC_5_CHOT.md` (Chấm nhị phân ĐẠT/LOẠI sau từng bước)
- `rules/CAM_NANG_DANG_VA_DO_SO_LIEU.md` + `SO_THU_NGHIEM.csv` (Hậu kỳ 15s, đăng an toàn, đo Outlier 48h)
- Bộ công cụ tự động trong `tools/` (`analyze_viral_ref.py` dùng `yt-dlp` + `ffmpeg` + `JuneYaooo/rea-video`, `install_viral_tools.ps1`, `setup_outfit.py`, `clean_watermark.py`, `lint_fashion_prompt.py`, `export_caption_docx.py`, `gen_koc_gemini.py`).
