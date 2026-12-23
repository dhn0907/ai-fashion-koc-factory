# AI Fashion KOC Factory — Nhà Máy Tự Động Làm Video Review Quần Áo (15 Giây)

> **Dành cho người mới chưa biết gì về code hay viết prompt:** Bạn chỉ cần thả **1 ảnh sản phẩm quần áo thật** và nhắn 1 câu tiếng Việt đời thường — AI Agent sẽ tự động tạo **KOC ảo trông như người thật**, tự viết kịch bản tốt nhất, tự kiểm lỗi prompt và đóng gói sẵn chữ Hook + Caption để bạn thả vào **Google Flow** ra video 10/10!

---

## Bắt đầu trong 4 bước (không cần biết kỹ thuật)

### Bước 1 — Mở thư mục Repo này bằng AI Agent
- Mở thư mục `ai-fashion-koc-factory` bằng **Antigravity**, **Orca**, **Claude Code** hoặc **Cursor**.
- AI sẽ tự động đọc file `AGENTS.md` và hiểu toàn bộ quy trình 5 bước.
- *(Nếu dùng **Antigravity**: có sẵn công cụ vẽ ảnh, chạy ngay không cần cài gì. Nếu dùng **Orca / Claude Code**: mở file `.env.example`, đổi tên thành `.env` rồi dán mã `GEMINI_API_KEY` của bạn vào để script `tools/gen_koc_gemini.py` tự vẽ ảnh).*

### Bước 2 — Thả ảnh quần áo vào chat & nhắn đúng 1 câu
> Ví dụ: *"Làm video cho bộ đồ này, tạo giúp tôi KOC gái Việt 1m55 trẻ trung."*
> *(Hoặc chỉ cần thả ảnh, AI sẽ tự hỏi gu KOC bạn thích — hoàn toàn không đụng hàng mặt ai!)*

AI sẽ tự chạy ngầm:
1. Soi kỹ ảnh sản phẩm (màu sắc, chất vải, cúc áo, đường may, điểm hack dáng).
2. Tạo **2 Ảnh Khóa KOC thật đồng nhất 100%** cùng khuôn mặt & cùng hành lang căn hộ:
   - `Before`: KOC mặc đồ cơ bản ôm chồng quần áo gấp gọn.
   - `After`: Đúng KOC đó mặc chuẩn 100% bộ đồ từ ảnh sản phẩm bạn gửi.
3. Tự chạy `tools/clean_watermark.py` xóa sạch dấu sao mờ góc ảnh.
4. Tự chấm chọn **1 kịch bản tốt nhất** và dừng lại cho bạn xem.

### Bước 3 — Xem 2 ảnh KOC & nhắn "Duyệt"
- AI tự viết **Prompt video 15s theo Khuôn Vàng** (chu môi/nháy mắt → búng tay cắt rụp đổi đồ → xoay 360° → tiến gần kéo nhẹ vạt áo khoe chất vải + nhạc không lời 138 BPM).
- AI tự chạy `tools/lint_fashion_prompt.py` đảm bảo **0 lỗi**.
- AI tự xuất file **Prompt `.txt`** + file **Word `.docx`** (Chữ Hook + Caption + 5 Hashtags + Comment ghim, up Google Drive không lỗi font).

### Bước 4 — Tạo video trên Google Flow & Kiểm lỗi QC
1. Mở [Google Flow](https://flow.google.com) (chọn model **Omni 1.2 Flash**).
2. Đính kèm **đúng 2 ảnh KOC (`Before` + `After`)** — *không cần up ảnh sản phẩm trải phẳng*.
3. Dán Prompt → bấm tạo video → tải video về thả vào thư mục `00_DROP_HERE/`.
4. Nhắn AI: *"Kiểm lỗi giúp tôi"* → AI tự soi **5 chốt QC Thời Trang** (ĐẠT thì đăng TikTok/Reels, chưa đạt AI tự viết bản `v2` sửa đúng chỗ lỗi!).

---

## Xem trước ví dụ thành phẩm 10/10
Mở thư mục `examples/OUTFIT-000_mau-10-diem/` để xem trực tiếp:
- `01_product_sample.jpg` (ảnh sản phẩm đầu vào)
- `02_koc01_before_clean.jpg` & `03_koc01_after_clean.jpg` (2 ảnh KOC AI tự tạo)
- `04_prompt_v5_10diem.txt` (prompt 0 lỗi)
- `05_video_thanh_pham_10diem.mp4` (video thành phẩm 10/10 chạy 1 phát trên Google Flow!)

---

## Cấu trúc Repo
- `AGENTS.md` & `SKILL.md`: Bộ não điều khiển tự động cho mọi AI Agent.
- `rules/`: Bộ não tinh gọn — Tư duy Viral & Chốt đơn 15s (`TU_DUY_VIRAL_THOI_TRANG.md`), 4 Khuôn Kịch bản xoay vòng (`4_KHUON_KICH_BAN.md`), Sổ Đen chống lỗi AI (`SO_DEN_THOI_TRANG.md`), Khuôn Vàng Prompt 15s, Checklist QC 5 chốt, Kho 20 câu Hook, Cẩm nang Hậu kỳ 15s & Đo số liệu 48h (`CAM_NANG_DANG_VA_DO_SO_LIEU.md`).
- `SO_THU_NGHIEM.csv`: Sổ thí nghiệm `KEEP / DISCARD` để đo hệ số nổ 48h và tự tối ưu kênh.
- `tools/`: 6 công cụ tự động:
  - `analyze_viral_ref.py` & `install_viral_tools.ps1`: Tự tải (`yt-dlp`) & mổ xẻ từng giây mọi link video viral mẫu TikTok/FB Reels bằng `JuneYaooo/rea-video` + `FFmpeg`!
  - `setup_outfit.py`, `clean_watermark.py`, `lint_fashion_prompt.py`, `export_caption_docx.py`, `gen_koc_gemini.py`.
- `my-koc/`: Nơi lưu gương mặt KOC độc quyền của riêng bạn (nếu muốn dùng cố định 1 mặt cho cả kênh).
- `00_DROP_HERE/`: Hộp thả video tải từ Google Flow về để AI tự soi lỗi QC.
- `outputs/`: Nơi tự động lưu từng bộ đồ (`OUTFIT-001`, `OUTFIT-002`...).
