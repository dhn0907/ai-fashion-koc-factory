# Checklist QC Nhị Phân (`ĐẠT / LOẠI` — Trượt 1 chốt = Sửa ngay!)

## A. QC Ảnh Khóa KOC (Cuối Bước 1 — Trước khi trình người dùng)
- [ ] **Chốt 1 (Độ thật người mẫu):** Da có kết cấu tự nhiên, ánh sáng đời thường như chụp iPhone (không láng nhựa kiểu búp bê AI).
- [ ] **Chốt 2 (Đồng nhất 100%):** Ảnh `Before` và `After` giống hệt 1 khuôn mặt, cùng góc phòng, cùng đồ decor nền.
- [ ] **Chốt 3 (Chuẩn sản phẩm):** Đúng màu sắc, đúng họa tiết, đúng số cúc/nút, đúng form dáng ảnh sản phẩm gốc.
- [ ] **Chốt 4 (Giải phẫu sạch):** Đủ 5 ngón tay tự nhiên trên mỗi bàn tay, không méo khớp.
- [ ] **Chốt 5 (Sạch watermark):** Đã chạy `clean_watermark.py`, 0 dấu sao `✦`, 0 chữ rác.

## B. QC Prompt (Cuối Bước 3 — Trước khi giao)
- [ ] Chạy `python tools/lint_fashion_prompt.py <file>` đạt **`PASS (0 errors)`**.
- [ ] Độ dài `≤ 600` từ, có `Instant sharp hard cut` ở `2.6s`, có `Strictly pure instrumental-only`.
- [ ] Có đủ file `.txt` + file Word `.docx` (Chữ Hook + Caption + 5 Hashtags + Comment ghim).

## C. QC Video Thành Phẩm từ Google Flow (Bước 4 — `00_DROP_HERE\`)
- [ ] **Chốt 1 (Khuôn mặt & Biểu cảm):** Tự nhiên, linh hoạt (chu môi/nháy mắt → mỉm cười → ngoái nhìn → cười tươi), không đơ cứng.
- [ ] **Chốt 2 (Chuyển cảnh `2.6s`):** Cắt rụp sạch sẽ đúng tiếng búng tay, **0% lỗi quần áo 2 màu dính nhau** ở mặt trước/sau.
- [ ] **Chốt 3 (Chuẩn sản phẩm 360°):** Màu vải, đường kẻ, cúc áo, túi sau giữ nguyên suốt 15s không nhảy hình.
- [ ] **Chốt 4 (Tay & Bối cảnh):** Tay đủ 5 ngón khi sờ vải/vén tóc; không mọc chân máy thừa góc khung hình.
- [ ] **Chốt 5 (Âm thanh):** Nhạc nền không lời sạch 100%, không có giọng hát lơ lớ; tiếng búng tay rõ nét.
