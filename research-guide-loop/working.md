# Working — Current state

> Cập nhật mỗi khi chuyển task. Last updated: 2026-11-25.

## Tóm tắt

- **FACT:** 31/134 guide đã bàn giao: 14 nhóm 1, 11 nhóm 2 và 6 nhóm 3. Danh sách ở `results.md`; trạng thái từng paper chỉ ở `plan.md`.
- **FACT:** Chuẩn nội dung là `prompt.md` (DEC-018, DEC-019, DEC-021, DEC-023, DEC-028); quy định và ví dụ đã đồng bộ trực tiếp với yêu cầu đọc độc lập. Research giữ vị trí nguồn; publish giải thích tại chỗ, không còn mã Sec/Table/Fig. `merge_check.py` không còn áp dụng (DEC-026); `_sources/` và báo cáo gộp chỉ là lịch sử.
- **DECISION:** Từ DEC-030, cổng A kiểm toàn bộ `paper.md` với nguồn trước Research; cổng B kiểm toàn bộ bản giải thích với nguồn trước lint/build. Quy tắc, bằng chứng và điều kiện đi tiếp ở `guide.md` §2.1–2.3; file cũ chưa có bằng chứng không được mặc nhiên coi là đã qua.
- **FACT:** `papers/` đã tải đủ 134 paper. Đợt tạo lại Markdown ngày 2026-11-11 theo DEC-029 chạy 134 ok; Adam được khôi phục bản cũ theo rào chắn engine (Q-015). SAM dùng bản arXiv đầy đủ và engine html. Còn 7 paper dùng engine pdf; mọi công thức phải đối chiếu trang render. Chi tiết chất lượng nguồn và cảnh báo ở Evidence DEC-029.
- **FACT:** `final_result/` đánh số theo năm xuất bản trong từng nhóm (DEC-032); giữ cùng số cho paper gốc và bản giải thích.
- **Current focus:** P3.7 Transformer-XL là paper kế tiếp.

## Current task

- TODO: Bắt đầu P3.7 `transformer-xl`; chốt phiên bản nguồn và làm cổng A trước Research.

## Paper kế tiếp sau Transformer-XL

| ID | Paper | Slug |
| --- | --- | --- |
| P3.8 | XLNet: Generalized Autoregressive Pretraining for Language Understanding | `xlnet` |
| P3.9 | ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators | `electra` |

## Blockers

- Không có.

## Next actions

1. Khi bàn giao Transformer-XL, chèn theo năm xuất bản và đánh lại số hai dãy PDF nhóm 03 nếu có thay đổi vị trí (DEC-032).
2. Nếu sửa hoặc rebuild tài liệu vừa giao, kiểm lại cổng tương ứng và xem PDF trước khi làm mới bản trong `final_result/`.

## Lưu ý cho agent tiếp theo

- `papers.md` và `prompt.md` read-only trừ khi người dùng cho phép (DEC-008). Ngày 2026-11-11, người dùng cho sửa `prompt.md` để đồng bộ DEC-028 và đổi URL SAM trong `papers.md` theo DEC-029; quyền này chỉ áp dụng các đợt sửa đó. Status paper chỉ sửa trong `plan.md`; URL trong `plan.md` phải khớp `papers.md` (script kiểm tra).
- Tooling: `guide.md` §8. Đối chiếu nguồn theo hai cổng §2.1–2.3 cho cả engine html và pdf; ghi bằng chứng trong research. Engine `pdf` mất ký hiệu toán → xem trang render; header không có cảnh báo vẫn chưa đủ chứng minh đúng nội dung.
- Chuẩn nội dung: `prompt.md`. Research file được dài và ghi nhãn; bản publish không nhãn, không chú thích số, không ghi chú pipeline, chỉ dùng claim `verified`. Viết một lần theo `prompt.md` §3 và §9: mỗi mục 1 đến 6 và mỗi kỹ thuật mở bằng đoạn nền (không bảng, không bằng chứng chi tiết) rồi phân tích. Mẫu tham chiếu: `../results/01-cnn-deeplearning/alexnet/` (làm bằng quy trình cũ nhưng cùng skeleton). Thư mục theo section: `results/<NN-group>/<slug>/` và `papers/<NN-group>/<slug>/` (DEC-024, bảng `SECTION_DIRS` ở `scripts/fetch_papers.py`); script tự tìm folder từ slug.
- Renderer chỉ nhận công thức `$$ … $$` trên một dòng và không hỗ trợ `\tfrac`, `\Bigl`, `\sqrt3`, `\frac1P` (mathtext); viết `\sqrt{3}`, `\frac{1}{P}`, `\left … \right`.
- Sub-agent (2026-11-06): agent mặc định `task` lỗi API key hết hạn; `scout` (chỉ đọc) và `reviewer` (đọc và sửa file) chạy được.
- Header guide dùng title gốc trong PDF khi khác `papers.md` (Q-006).
