# Working — Current state

> Cập nhật mỗi khi chuyển task. Last updated: 2026-11-25.

## Tóm tắt

- **FACT:** 31/134 guide đã bàn giao: 14 nhóm 1, 11 nhóm 2 và 6 nhóm 3. Danh sách ở `results.md`; trạng thái từng paper chỉ ở `plan.md`.
- **FACT:** Chuẩn nội dung là `prompt.md` (DEC-018, DEC-019, DEC-021, DEC-023, DEC-028); quy định và ví dụ đã đồng bộ trực tiếp với yêu cầu đọc độc lập. Research giữ vị trí nguồn; publish giải thích tại chỗ, không còn mã Sec/Table/Fig. `merge_check.py` không còn áp dụng (DEC-026); `_sources/` và báo cáo gộp chỉ là lịch sử.
- **DECISION:** Từ DEC-030, cổng A kiểm toàn bộ `paper.md` với nguồn trước Research; cổng B kiểm toàn bộ bản giải thích với nguồn trước lint/build. Quy tắc, bằng chứng và điều kiện đi tiếp ở `guide.md` §2.1–2.3; file cũ chưa có bằng chứng không được mặc nhiên coi là đã qua.
- **FACT:** `papers/` đã tải đủ 134 paper. Đợt tạo lại Markdown ngày 2026-11-11 theo DEC-029 chạy 134 ok; Adam được khôi phục bản cũ theo rào chắn engine (Q-015). SAM dùng bản arXiv đầy đủ và engine html. Còn 7 paper dùng engine pdf; mọi công thức phải đối chiếu trang render. Chi tiết chất lượng nguồn và cảnh báo ở Evidence DEC-029.
- **FACT:** `final_result/` đánh số theo năm xuất bản trong từng nhóm (DEC-032); giữ cùng số cho paper gốc và bản giải thích.
- **Current focus:** Lô viết lại P2.1–P2.3 đã bàn giao; nếu tiếp tục nhóm 02, paper kế tiếp là P2.4 YOLO. P3.7 Transformer-XL vẫn đứng đầu backlog chưa xuất bản.

## Current task

- TODO: Khi mở lô viết lại kế tiếp ở nhóm 02, bắt đầu với P2.4: kiểm hiệu lực cổng A, bổ sung ví dụ và kiểm dạy lại trước cổng B. Không tự mở các bản đã giao ngoài lô được yêu cầu.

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
- Chuẩn nội dung: `prompt.md`. Research file được dài và ghi nhãn; bản publish không nhãn, không chú thích số, không ghi chú pipeline, chỉ dùng claim ngoài paper đã `verified`. Viết trực tiếp một bản theo `prompt.md` §3–5; mở từ vấn đề và ví dụ rồi mới phân tích. Mẫu theo quy trình hiện hành: `../results/01-cnn-deeplearning/alexnet/`. Thư mục theo section: `results/<NN-group>/<slug>/` và `papers/<NN-group>/<slug>/` (DEC-024); script tự tìm folder từ slug.
- Với object detection, giữ thuật ngữ **bounding box**, giải thích bằng hình chữ nhật bao quanh vật thể ở lần đầu; không dùng “hộp” làm tên thuật ngữ. Giữ riêng `proposal` (vùng ứng viên) và `anchor` (bounding box tham chiếu đặt sẵn).
- Renderer chỉ nhận công thức `$$ … $$` trên một dòng và không hỗ trợ `\tfrac`, `\Bigl`, `\sqrt3`, `\frac1P` (mathtext); viết `\sqrt{3}`, `\frac{1}{P}`, `\left … \right`.
- Sub-agent (2026-11-06): agent mặc định `task` lỗi API key hết hạn; `scout` (chỉ đọc) và `reviewer` (đọc và sửa file) chạy được.
- Header guide dùng title gốc trong PDF khi khác `papers.md` (Q-006).

## Paper-vlm — Session 1 (tracker riêng)

- **FACT:** Đã tạo 7 bản `paper.md` theo thứ tự đọc. Chỉ ViT qua cổng A; không mở Research/Editorial theo phạm vi lần này. Bằng chứng tại `../paper-vlm/results/01-foundations-patch-features/<slug>/<slug>.research.md`.
- **Blocker:** V1.2–V1.7 còn sai lệch trích xuất; xem Q-016 và tracker `../paper-vlm/plan.md`. Khi mở lại, xử lý lần lượt từ DINO và đối chiếu lại với PDF trước khi dùng Markdown làm nguồn Research. Không thay đổi công việc của backlog chính.
