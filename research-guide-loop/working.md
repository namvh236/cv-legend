# Working — Current state

> Cập nhật mỗi khi chuyển task. Last updated: 2026-12-14 (P5.7–P5.9 xong; nhóm 5 đạt 9/12).

## Tóm tắt

- **FACT:** 50/154 guide đã bàn giao: 14 nhóm 1, 11/12 nhóm 2, 9/10 nhóm 3, 7 nhóm 4 và 9/12 nhóm 5. Danh sách ở `results.md`; trạng thái từng paper chỉ ở `plan.md`.
- **FACT:** 2026-12-14 recheck độc lập P5.4–P5.6 (mọi số đối chiếu research + paper gốc, đọc dễ hiểu lần dùng đầu): trị số headline đúng; đã sửa lỗi ngữ cảnh/thuật ngữ gồm SimCLR §6 transfer (augmentation giai đoạn fine-tune), BYOL §1 (negative pair, không phải positive) và §6 (hai baseline giám sát khác nhau), DINO (ô Pred. hàng 6, Paris mức khó, hiệu multi-crop suy ra 1,8–4,8 điểm, bối cảnh bảy chế độ Table 10) và bổ gloss. Cổng B recheck pass trong research từng paper; lint 0 lỗi; PDF build lại và chép `final_result/`.
- **FACT:** 2026-12-14 lô P5.7–P5.9 hoàn thành đúng workflow (cổng A/B + teach-back pass cả ba): errata đã áp vào `scripts/paper_errata.json` và tái tạo `paper.md` (VICReg E1–E3, Barlow D1, MAE 14 entry); lint 0 lỗi (1/22/25 warn có lý do); PDF 12/13/14 trang đã build, xem contact-sheet toàn bộ và chép `final_result/` theo DEC-032 (7-Barlow Twins, 8-VICReg, 9-MAE — Barlow ICML 2021, VICReg ICLR 2022 và MAE CVPR 2022 theo năm kỷ yếu chính thức, hoà năm theo thứ tự ID plan). Lưu ý kỹ thuật: find của errata áp trên bản md tiền-assemble, không phải văn bản trong file đã xuất (converter gộp dòng trống khi assemble).
- **FACT:** Chuẩn nội dung là `prompt.md` (DEC-018, DEC-019, DEC-021, DEC-023, DEC-028); quy định và ví dụ đã đồng bộ trực tiếp với yêu cầu đọc độc lập. Research giữ vị trí nguồn; publish giải thích tại chỗ, không còn mã Sec/Table/Fig. `merge_check.py` không còn áp dụng (DEC-026); `_sources/` và báo cáo gộp chỉ là lịch sử.
- **DECISION:** Từ DEC-030, cổng A kiểm toàn bộ `paper.md` với nguồn trước Research; cổng B kiểm toàn bộ bản giải thích với nguồn trước lint/build. Quy tắc, bằng chứng và điều kiện đi tiếp ở `guide.md` §2.1–2.3; file cũ chưa có bằng chứng không được mặc nhiên coi là đã qua.
- **FACT:** `papers/` đã tải đủ 154 paper (20 paper thêm 2026-12-14 tải bằng `fetch_papers.py --arxiv-src`; riêng `siglip` chỉ có PDF, không có LaTeX source). Sau đợt tạo lại Markdown theo DEC-029 (2026-11-11), riêng Adam đã được tái tạo từ HTML v8 với các khác biệt đối chiếu PDF v9 (Q-015). SAM dùng bản arXiv đầy đủ và engine html. Công thức trên các nguồn dùng engine pdf phải đối chiếu trang render.
- **FACT:** `final_result/` đánh số theo năm xuất bản trong từng nhóm (DEC-032); giữ cùng số cho paper gốc và bản giải thích.
- **Current focus:** Nhóm 05 — Vision Transformer & Self-Supervised Vision (đang dở 9/12; paper tiếp theo P5.10 BEiT).

## Current task

- **TODO:** P5.10 BEiT: BERT Pre-Training of Image Transformers (`beit`).

## Blockers

- Chưa có blocker được ghi nhận cho P5.10; chưa kiểm cổng A.

## Next actions

1. Mỗi paper: đối chiếu toàn bộ `paper.md` + figures với PDF gốc (cổng A) -> Research (§2.4 teach-back) -> Editorial -> cổng B -> lint/build/QA; mọi sai lệch trích xuất phải có giá trị đúng theo PDF. Errata do agent đề xuất chính xác trong research; agent chính áp vào `scripts/paper_errata.json`, tạo lại `paper.md` và kiểm lại phần đã sửa (§2.3) trước khi chốt. Lưu ý HTML LaTeXML có thể in sai số bảng/hình trong câu, số 0 đệm `\phantom{0}`, hình pgfplots thành chữ rời. Bài học P5.6: bước khôi phục số trích dẫn chạy trước errata nên `find` dùng số tham chiếu dạng PDF; entry `find` quá dài có thể tách thành nhiều entry ngắn neo vào đuôi hàng (không chứa NBSP).
2. Nếu sửa hoặc rebuild tài liệu vừa giao, kiểm lại cổng tương ứng và xem PDF trước khi làm mới bản trong `final_result/`.

## Lưu ý cho agent tiếp theo

- `papers.md` và `prompt.md` read-only trừ khi người dùng cho phép (DEC-008). Ngày 2026-11-11, người dùng cho sửa `prompt.md` để đồng bộ DEC-028 và đổi URL SAM trong `papers.md` theo DEC-029; quyền này chỉ áp dụng các đợt sửa đó. Status paper chỉ sửa trong `plan.md`; URL trong `plan.md` phải khớp `papers.md` (script kiểm tra).
- Tooling: `guide.md` §8. Đối chiếu nguồn theo hai cổng §2.1–2.3 cho cả engine html và pdf; ghi bằng chứng trong research. Engine `pdf` mất ký hiệu toán → xem trang render; header không có cảnh báo vẫn chưa đủ chứng minh đúng nội dung.
- Chuẩn nội dung: `prompt.md`. Research file được dài và ghi nhãn; bản publish không nhãn, không chú thích số, không ghi chú pipeline, chỉ dùng claim ngoài paper đã `verified`. Viết trực tiếp một bản theo `prompt.md` §3–5; mở từ vấn đề và ví dụ rồi mới phân tích. Mẫu theo quy trình hiện hành: `../results/01-cnn-deeplearning/alexnet/`. Thư mục theo section: `results/<NN-group>/<slug>/` và `papers/<NN-group>/<slug>/` (DEC-024); script tự tìm folder từ slug.
- Với object detection, giữ thuật ngữ **bounding box**, giải thích bằng hình chữ nhật bao quanh vật thể ở lần đầu; không dùng “hộp” làm tên thuật ngữ. Giữ riêng `proposal` (vùng ứng viên) và `anchor` (bounding box tham chiếu đặt sẵn).
- Renderer chỉ nhận công thức `$$ … $$` trên một dòng và không hỗ trợ `\tfrac`, `\Bigl`, `\sqrt3`, `\frac1P` (mathtext); viết `\sqrt{3}`, `\frac{1}{P}`, `\left … \right`.
- Sub-agent (2026-11-06): agent mặc định `task` lỗi API key hết hạn; `scout` (chỉ đọc) và `reviewer` (đọc và sửa file) chạy được. Cập nhật 2026-12-14: lane `task` vẫn 401; lane `reviewer` (viết file qua bash heredoc) đã hoàn thành trọn lô P5.1–P5.3.
- Header guide dùng title gốc trong PDF khi khác `papers.md` (Q-006).

## Paper-vlm — Session 1 (tracker riêng)

- **FACT:** Đã tạo 7 bản `paper.md` theo thứ tự đọc. ViT, DINO, iBOT, DINOv2 và Registers đã qua cổng A (iBOT/DINOv2/Registers ngày 2026-12-01, đủ trang); chưa mở Research/Editorial. Bằng chứng tại `../paper-vlm/results/01-foundations-patch-features/<slug>/<slug>.research.md`.
- **Blocker:** V1.6 ADE20K và V1.7 DINOv3 còn `fail` cổng A; xem Q-016 và tracker `../paper-vlm/plan.md`. Lượt sửa tiếp theo bắt đầu từ ADE20K. Không thay đổi công việc của backlog chính.
