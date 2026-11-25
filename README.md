# cv-legend — Hướng dẫn đọc paper AI bằng tiếng Việt

Dự án xây dựng **một tài liệu PDF tiếng Việt cho mỗi paper** trong một lộ trình ~134 research paper AI kinh điển và mới: CNN → detection/segmentation → Transformer/NLP → self-supervised vision → generative AI → LLM, alignment, multimodal, agents → DeepSeek và hệ sinh thái open-weight.

Mỗi paper có một bản giải thích. Phần đầu đi từ vấn đề, chỗ cách cũ vướng và một ví dụ cụ thể, sao cho người chưa biết ML/DL có thể kể lại ý chính. Dấu mốc **Phân tích kỹ thuật.** báo chỗ bắt đầu cấu hình, công thức và bằng chứng trong cùng tài liệu. Năm tài liệu đầu (AlexNet, LeNet, VGG, GoogLeNet, ResNet) được làm bằng cách viết hai bản nháp rồi gộp (DEC-021); `_sources/` và `merge-report` không phải sản phẩm.

Bản giao cuối nằm ở [`final_result/`](final_result/). Bản giải thích (`paper_explain/`) và paper gốc (`paper_original/`) có cùng tên `<n>-<Tên>.pdf` trong thư mục nhóm tương ứng. Mỗi nhóm đánh số `1-`, `2-`, … theo năm xuất bản từ cũ đến mới (DEC-032).

Tài liệu được viết bởi AI agent theo một chuẩn cố định (Paper Analysis Publishing Standard): nghiên cứu và kiểm chứng nguồn tách riêng khỏi biên tập. Workflow bắt buộc đối chiếu bản trích xuất với paper gốc, rồi đối chiếu toàn bộ bản giải thích với nguồn trước khi xuất bản; không chỉ kiểm số liệu mà còn kiểm câu văn, cơ chế, đóng góp và ý nghĩa nghiên cứu.

## Cấu trúc thư mục

```text
cv-legend/
├── README.md                  # file này
├── pyproject.toml, uv.lock    # thư viện Python + version đã khoá (dùng qua `uv run`)
├── research-guide-loop/       # "bộ nhớ" của dự án: hướng dẫn + trạng thái
│   ├── papers.md              # danh sách paper + link (nguồn gốc, read-only)
│   ├── prompt.md              # Publishing Standard: template, văn phong, luật linter/renderer (read-only)
│   ├── guide.md               # runbook: quy trình xử lý 1 paper, naming, QA, tooling
│   ├── overview.md            # mục tiêu, phạm vi, nguyên tắc lâu dài
│   ├── plan.md                # roadmap + tracker trạng thái từng paper
│   ├── working.md             # đang làm gì, blocker, việc tiếp theo
│   ├── results.md             # guide đã hoàn thành + insight đã xác nhận
│   ├── decisions.md           # nhật ký quyết định (DEC-xxx)
│   ├── questions.md           # câu hỏi mở, link sai, unknowns (Q-xxx)
│   └── changelog.md           # lịch sử thay đổi quan trọng
├── papers/                    # nguồn (sinh bởi scripts, không sửa tay)
│   ├── manifest.json
│   └── <slug>/
│       ├── paper.pdf | paper.html [, source.tar.gz]   # bản gốc (fetch_papers.py)
│       ├── paper.md           # bản Markdown để đọc (paper_to_md.py)
│       └── figures/           # hình trích từ paper
├── results/                   # SẢN PHẨM: 1 folder / paper
│   └── <slug>/
│       ├── <slug>.research.md # giai đoạn Research (số liệu, suy luận, đăng ký claim; không build PDF)
│       ├── <slug>.md, <slug>.pdf                   # TÀI LIỆU DUY NHẤT của paper (viết một lần; build_pdf.py)
│       ├── (5 paper đầu còn <slug>-merge-report.md và _sources/ của quy trình gộp cũ)
│       ├── lint-report.md     # lint_guide.py
│       └── figures/           # hình được nhúng trong tài liệu
└── scripts/
    ├── fetch_papers.py        # tải toàn bộ paper trong papers.md
    ├── paper_to_md.py         # PDF/HTML → papers/<NN-group>/<slug>/paper.md + figures/
    ├── paper_pdf.py           # render trang PDF thành ảnh (đối chiếu công thức/số liệu)
    ├── lint_guide.py          # kiểm tra tài liệu theo chuẩn (L-01…L-29)
    ├── merge_check.py         # (cũ) đối chiếu bản gộp với hai bản nháp, chỉ cho 5 paper đầu
    ├── build_pdf.py           # lint, rồi Markdown → PDF A4 (font trong scripts/fonts/)
    └── fonts/                 # Noto Serif, Noto Sans Bold, Noto Sans Mono (OFL)
```

`<slug>` là tên ngắn của paper (vd `resnet`, `attention-is-all-you-need`), được gán sẵn trong `research-guide-loop/plan.md` và dùng chung cho `papers/` lẫn `results/`.

## Mỗi paper gồm những gì

Theo `research-guide-loop/prompt.md`:

- **Tài liệu:** Bài toán và bối cảnh · Kiến thức nền · Kiến trúc · Các kỹ thuật cốt lõi · Cấu hình huấn luyện · Kết quả · Phân tích phản biện · Thảo luận và ý nghĩa nghiên cứu · Thuật ngữ (tuỳ chọn).
- **Lớp nền:** cho thấy điều cần làm, cách cũ vướng ở đâu và cách mới thay đổi thao tác gì. Người đọc có thể hiểu ý chính mà không cần đọc công thức hay bảng.
- **Lớp phân tích:** nối ví dụ với cơ chế trong paper, rồi trình bày cấu hình, số liệu và giới hạn. Mục Phân tích phản biện chỉ có lớp này (`prompt.md` §3–4).

Quy tắc chính:

- Dùng tiếng Việt rõ ràng để giải thích. Giữ tên kỹ thuật tiếng Anh chuẩn như `layer`, `network`, `feature map` và `token`; giải thích tại lần đầu cần dùng, không đổi tên giữa các mục.
- Bản publish không có nhãn nguồn trong câu, không chú thích số, không ghi chú pipeline; số liệu kèm bối cảnh thí nghiệm (dataset, split, một mô hình hay ensemble).
- Mọi claim về công trình khác phải được kiểm chứng bằng cách đọc nguồn gốc (`verified` trong research file); claim chưa kiểm chứng bị chặn khỏi bản publish.
- Không bịa: chi tiết paper không nói → *"Paper không nói rõ."*

Mẫu tham chiếu: `results/01-cnn-deeplearning/alexnet/` (paper đầu tiên theo chuẩn này và là bản gộp đầu tiên, đang chờ người dùng duyệt).

## Workflow

```text
papers.md ──fetch_papers.py──▶ papers/<NN-group>/<slug>/paper.pdf ──paper_to_md.py──▶ paper.md + figures/
──Cổng A: đối chiếu toàn bộ bản trích xuất với bản gốc──▶ Research: <slug>.research.md + kiểm chứng claim ngoài paper
──▶ Editorial: một bản với lớp nền rồi phân tích ──▶ kiểm dạy lại và rà thuật ngữ (guide.md §2.4)
──Cổng B: đối chiếu mọi số liệu, câu văn, tư tưởng và ý nghĩa nghiên cứu với nguồn──▶ lint_guide.py (≤ 3 vòng)
──▶ build_pdf.py ──QA checklist (guide.md §5)──▶ cập nhật plan / working / results / questions / changelog
```

- Thứ tự xử lý: theo đúng thứ tự `papers.md` (Section 1 → 20).
- Một paper chỉ được đánh dấu `completed` khi qua toàn bộ checklist trong `research-guide-loop/guide.md` §5.
- Hai cổng A/B đọc trực tiếp bản gốc, kiểm toàn bộ chứ không lấy mẫu; bằng chứng và kết quả `pass`/`fail` lưu trong `<slug>.research.md`. Còn sai lệch/chưa xác minh thì không đi tiếp. Thay nguồn hoặc sửa nội dung phải kiểm lại theo `guide.md` §2.1–2.3 (DEC-030).
- Đây là kiểm chứng nội dung bắt buộc của workflow, chưa phải chức năng tự động của converter/linter/build. Lint sạch không chứng minh trung thành với nguồn; các file cũ không được tự coi là đã qua cổng mới.

## Chạy scripts

Yêu cầu: Python 3.10+; [`uv`](https://github.com/astral-sh/uv). Thư viện và version được khoá trong `pyproject.toml` + `uv.lock`; `uv run` (chạy từ root repo) tự tạo `.venv/` đúng các version đó. Cập nhật thư viện: sửa version trong `pyproject.toml` rồi chạy `uv lock`.

```bash
# 1. Tải bản gốc (stdlib, bỏ qua file đã có; --arxiv-src kèm LaTeX source của bài arXiv)
python3 scripts/fetch_papers.py --dry-run
python3 scripts/fetch_papers.py
python3 scripts/fetch_papers.py --only P1.3,P1.5

# 2. Chuyển sang Markdown (bỏ qua paper đã có paper.md; --force để tạo lại)
uv run scripts/paper_to_md.py --all
uv run scripts/paper_to_md.py P1.3 resnet

# 3. Xem trang PDF để thực hiện cổng A và đối chiếu nguồn ở cổng B (guide.md §2)
uv run scripts/paper_pdf.py render <slug> 3 6     # → /tmp/papers/<slug>/p03.png, p06.png

# 4. Chỉ lint/build khi bản giải thích đã qua hai cổng đối chiếu nguồn, bằng chứng còn hiệu lực
uv run scripts/lint_guide.py <slug>               # → results/<NN-group>/<slug>/lint-report.md, exit 1 nếu có error
uv run scripts/build_pdf.py <slug>                # lint rồi build → results/<NN-group>/<slug>/<slug>.pdf
uv run scripts/merge_check.py <slug>              # (cũ, 5 paper đầu) đối chiếu bản gộp với _sources/ → results/<NN-group>/<slug>/<slug>-merge-report.md
```

`paper_to_md.py` dùng HTML của arXiv cho bài arXiv (giữ công thức dạng LaTeX, tải hình), và pymupdf4llm cho PDF còn lại (ký hiệu toán có thể mất — header của `paper.md` ghi rõ). Với bài arXiv, mỗi request cách nhau 3 giây theo yêu cầu của arXiv nên chạy `--all` mất khá lâu.

Với ảnh HTML thiếu đã có đối chiếu nguồn (như các panel GPT-3), converter có thể đọc đúng mục ảnh từ `source.tar.gz` đã chốt SHA-256. Với bảng PDF có ký hiệu hoặc cột bị mất khi tách chữ, errata có thể giữ ảnh cắt từ vùng gốc. Cả hai vẫn cần kiểm cổng A theo runbook.

Kết quả tải ghi trong `papers/manifest.json` (status, kích thước, sha256). Paper có status `blocked` trong `plan.md` bị bỏ qua (trừ khi gọi `--only`). Script trả exit code 1 nếu có paper tải lỗi.

## Trạng thái và vấn đề đã biết

- Tiến độ từng paper: `research-guide-loop/plan.md` (tracker) và `research-guide-loop/results.md` (đã hoàn thành).
- Việc hiện tại / blocker: `research-guide-loop/working.md`.
- Link trong `papers.md` đã được kiểm tra với title thật (2026-10-06); link sai đã sửa, entry còn treo được ghi trong `research-guide-loop/questions.md`.

## Dành cho AI agent

Đọc theo thứ tự: `research-guide-loop/overview.md` → `plan.md` → `working.md` → `guide.md` → `papers.md` → `results.md` → `decisions.md` → `questions.md` → `prompt.md`. Không sửa `papers.md` / `prompt.md` khi chưa được người dùng cho phép; phân biệt rõ FACT / HYPOTHESIS / DECISION / TODO trong mọi file trạng thái.
