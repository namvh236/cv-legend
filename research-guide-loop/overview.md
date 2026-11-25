# Overview — `research-guide-loop`

> Stable context. Chỉ sửa khi bản chất project thay đổi. Trạng thái ngắn hạn: `working.md`.

## Project là gì

Một **research memory system** để agent lần lượt tạo **một tài liệu PDF tiếng Việt cho mỗi paper** (DEC-021, DEC-023) cho danh sách AI/ML papers trong `papers.md`. Mỗi paper → một folder riêng `cv-legend/results/<NN-group>/<slug>/` (research file, tài liệu `.md`, PDF, `lint-report.md`, `figures/`), trong đó `<NN-group>` là section của `papers.md` (vd `01-cnn-deeplearning`, DEC-024).

## Tại sao tồn tại

- Người dùng muốn tự học một lộ trình papers AI lớn (CNN → detection → Transformer → generative → LLM → multimodal → agents → DeepSeek/open-weight) theo cách hiểu **trực giác và "tại sao"**, không chỉ đọc abstract.
- Các agent khác nhau cần tiếp tục công việc mà người dùng không phải mô tả lại context.

## Người dùng

- **Lớp nền** (đầu bài và đầu các mục cần dẫn nhập): người chưa học ML/DL có thể hiểu và kể lại ý cốt lõi bằng lời thường, không cần biết code hay ký hiệu (DEC-033).
- **Lớp phân tích** (sau lớp nền, cùng mục): người đã có nền ML/DL, muốn hiểu sâu, đánh giá hoặc tái lập.
- Đọc lời giải thích bằng tiếng Việt; giữ tên kỹ thuật tiếng Anh nhất quán giữa các paper, giải thích bằng thao tác cụ thể trước khi gọi tên.

## Vai trò của agent

Người viết kỹ thuật theo hai giai đoạn độc lập (`prompt.md`): **Research** (đọc, tính, kiểm chứng nguồn gốc, ghi nhãn) rồi **Editorial** (biên tập thành tài liệu publish không nhãn, không ghi chú pipeline).

## Cách project hoạt động

| Layer | File | Vai trò |
| --- | --- | --- |
| Backlog (read-only) | `papers.md` | Danh sách papers + link, 20 sections |
| Instruction (read-only) | `prompt.md` | Publishing Standard: template, văn phong, luật linter/renderer |
| Runbook | `guide.md` | Quy trình từng bước xử lý 1 paper, naming, QA, cập nhật state |
| Roadmap + tracker | `plan.md` | Phases, thứ tự, status từng paper |
| Current state | `working.md` | Đang làm gì, next action, blockers |
| Validated knowledge | `results.md` | Index guide đã hoàn thành + insight đã xác nhận |
| Decision log | `decisions.md` | Quyết định + lý do |
| Unknowns | `questions.md` | Câu hỏi mở, contradiction |
| History | `changelog.md` | Milestone thay đổi project state |
| Output | `../results/<NN-group>/<slug>/` | `<slug>.research.md` (không in), `<slug>.md` + `<slug>.pdf`, `lint-report.md`, `figures/` |
| Paper sources | `../papers/<NN-group>/<slug>/` (`paper.pdf`/`paper.html`, `paper.md`, `figures/`) + `../papers/manifest.json` | Bản gốc tải bằng `../scripts/fetch_papers.py`; bản Markdown sinh bằng `../scripts/paper_to_md.py` |
| Tooling | `../scripts/` | Tải, chuyển `.md`, render trang, lint, build PDF (xem `guide.md` §8) |

Thứ tự đọc cho agent mới: `overview.md` → `plan.md` → `working.md` → `guide.md` → `papers.md` → `results.md` → `decisions.md` → `questions.md` → `prompt.md`.

## Paper-reading workflow (tổng quan)

```text
Chọn paper (plan.md) → tải bản gốc PDF/HTML → chuyển paper.md + figures/
→ Cổng A: đối chiếu toàn bộ bản trích xuất với bản gốc (guide.md §2.1)
→ Research: <slug>.research.md + kiểm chứng claim ngoài paper → Editorial: viết <slug>.md một lần
→ Kiểm dạy lại và rà thuật ngữ (guide.md §2.4)
→ Cổng B: đối chiếu mọi số liệu, câu văn và ý nghĩa nghiên cứu với bản gốc (guide.md §2.2)
→ lint_guide.py (≤ 3 vòng) → build_pdf.py → QA checklist (guide.md §5) → cập nhật state
```

Chi tiết: `guide.md`.

## Phạm vi

- Một tài liệu publish cho từng paper trong `papers.md`, đúng template `prompt.md`.
- Theo dõi tiến độ, quyết định, câu hỏi mở.

## Ngoài phạm vi

- Sửa nội dung/ý nghĩa `papers.md`, `prompt.md`.
- Vòng đọc 2+ (chưa được định nghĩa — xem `questions.md`).
- Reproduce experiment, viết code, chạy model.
- Thêm paper ngoài `papers.md`.

## Output mong muốn

`cv-legend/results/<NN-group>/<slug>/<slug>.pdf` (nguồn `.md` cùng thư mục, kèm `<slug>.research.md` và `lint-report.md`; `figures/` cho hình được nhúng) — một folder / paper, nằm trong folder nhóm theo section của `papers.md` (entry trùng dùng chung 1 folder ở nhóm của ID đầu), tiếng Việt, đúng đối tượng và template, không nhãn nguồn trong câu, số liệu kèm bối cảnh thí nghiệm, claim ngoài paper đã kiểm chứng. Bản giao cuối nằm ở `final_result/`.

## Nguyên tắc lâu dài

1. **Không bịa**: chi tiết paper không nói → "Paper không nói rõ."; phần PDF không đọc được → nói rõ, không đoán.
2. Phân biệt **FACT / HYPOTHESIS / DECISION / TODO** trong mọi state file.
3. Không đánh dấu `completed` khi chưa có file guide đạt Definition of Done (`guide.md` §5).
4. `papers.md`, `prompt.md` là read-only; trạng thái paper sống ở `plan.md`.
5. Mỗi file chỉ giữ thông tin thuộc trách nhiệm của nó; tránh duplicate.
6. Hai cổng đối chiếu nguồn (DEC-030) phải có bằng chứng `pass` còn hiệu lực trong research trước khi đi tiếp; lint/converter chạy thành công không chứng minh nội dung đúng. Quy tắc và xử lý sai lệch ở `guide.md` §2.
7. **If I cannot teach it, I don't understand it.** Đi từ bản chất vấn đề, giải thích ý cốt lõi đủ đơn giản để dạy lại cho trẻ 5 tuổi, rồi mới đào sâu. Đơn giản không có nghĩa là bỏ điều kiện của nguồn (DEC-033).
