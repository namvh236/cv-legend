# Questions — Open questions & unknowns

> FACT = đã biết từ file; HYPOTHESIS = tin là đúng nhưng chưa kiểm chứng; câu hỏi = cần trả lời.

## Source / backlog questions

### Q-001 — `papers.md` có entry trùng (Mamba)

status: resolved (DEC-005)
priority: low
related_papers: P7.4, P18.1
notes: FACT: cùng title + URL `2312.00752`. Một folder chung `mamba/` (trong cả `papers/` và `results/`).

### Q-002 — URL của AlexNet có đúng paper không?

status: resolved (DEC-011) — link trong `papers.md` đã thay bằng bản NeurIPS 2012
priority: high
related_papers: P1.2
notes: FACT (arXiv API, 2026-10-06): `1404.5997` = "One weird trick for parallelizing convolutional neural networks" (Krizhevsky 2014), **không phải** AlexNet. Nguồn đúng đã kiểm tra (PDF tải được, trang 1 đúng title + Krizhevsky/Sutskever/Hinton): https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf.

### Q-003 — URL của Dropout có đúng paper không?

status: resolved (DEC-011) — link trong `papers.md` đã thay bằng bản JMLR 2014
priority: high
related_papers: P1.7
notes: FACT (arXiv API, 2026-10-06): `1207.0580` = "Improving neural networks by preventing co-adaptation of feature detectors" (bản 2012), khác title JMLR 2014 trong `papers.md`. Bản JMLR đã kiểm tra (PDF 30 trang, đúng title): https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf.

### Q-004 — Áp dụng cấu trúc `prompt.md` cho "The Bitter Lesson" thế nào?

status: open
priority: medium
related_papers: P12.2
notes: FACT: link là trang HTML (essay), không phải PDF. Nhiều mục (Figure, Training, Experiments, Ablation) có thể không áp dụng. Đề xuất (HYPOTHESIS): giữ đủ heading, ghi "Paper không nói rõ / không áp dụng" — cần xác nhận khi tới paper.

### Q-005 — Link Section 17 (DeepSeek-V4, V4.1-Flash) có tồn tại và khớp title không?

status: resolved
priority: medium
related_papers: P17.1, P17.2
notes: FACT (arXiv API, 2026-10-06): cả hai ID tồn tại, title khớp `papers.md`. API ghi ngày published 2026-04-26 (2606.19348) và 2026-09-17 (2609.19969).

### Q-006 — Title trong `papers.md` khác title gốc có ảnh hưởng không?

status: resolved
priority: low
related_papers: P1.9, P2.9, P4.7, P5.5, P6.2, P9.2, P18.2, P19.3
notes: FACT (arXiv API, 2026-10-06): các entry này đúng paper, chỉ khác title (vd P4.7 title gốc "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints"; P19.3 title gốc "2 OLMo 2 Furious"). Quy ước: header guide dùng title gốc trong PDF, ghi chú title trong `papers.md`.

### Q-013 — Link Transformer-XL sai

status: resolved (DEC-011) — link trong `papers.md` đã thay bằng `1901.02860`
priority: high
related_papers: P3.7
notes: FACT (arXiv API, 2026-10-06): `1901.02834` = "Black hole magnetosphere with small scale flux tubes--II. Stability and dynamics" (thiên văn). Bài đúng: `1901.02860` "Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context" → https://arxiv.org/pdf/1901.02860. FACT (2026-12-01): đã đối chiếu PDF v3 của URL thay thế và bàn giao P3.7; bằng chứng trong `transformer-xl.research.md`.

### Q-014 — Link LLaVA-NeXT sai; LLaVA-NeXT không có paper arXiv

status: answered (2026-11-06, DEC-025) — người dùng yêu cầu tải đủ và tự tìm link đúng; dùng blog post gốc, P20.1 `planned`, đã tải `paper.html`
priority: low
related_papers: P20.1
notes: FACT (2026-10-06): `2406.16837` = "A Certifiable Algorithm for Simultaneous Shape Estimation and Object Tracking". arXiv search title "LLaVA-NeXT" chỉ ra "LLaVA-NeXT-Interleave" (2407.07895, nội dung khác). Trang có đúng title "LLaVA-NeXT: Improved reasoning, OCR, and world knowledge" là blog post: https://llava-vl.github.io/blog/2024-01-30-llava-next/. Lựa chọn: dùng blog (HTML, không phải paper chính thức) hoặc thay bằng paper khác.

### Q-015 — Adam giữ bản Markdown cũ do engine tự đổi khi tạo lại corpus

status: answered (2026-12-09) — HTML v9 chỉ bọc PDF; dùng HTML v8 làm đầu vào, giữ PDF v9 làm chuẩn.
priority: medium
related_papers: P4.1
notes: FACT (2026-11-11, DEC-029): lần chạy `paper_to_md.py --all --force` thành công nhưng `adam` đổi engine pdf → html ngoài dự kiến. Đã khôi phục nguyên `paper.md` và `figures/` từ `/tmp/papers-md-backup-2026-11-11.tar`; paper này còn dùng bản Markdown cũ, chưa có các bản sửa của converter. Cần đối chiếu HTML/PDF trước khi chấp nhận đổi engine và tạo lại riêng; không thay status trong `plan.md`.
notes (2026-12-09): FACT: Hai PDF có 15 trang; khác nội dung ở cơ quan/email tác giả, điều kiện $\beta_2$ trong đoạn RMSProp và vế phải công thức truy hồi AdaMax. Tái tạo `paper.md` riêng, phục hồi các khác biệt trên và dùng ảnh cắt từ PDF v9 cho hai thuật toán và các đồ thị. PDF gốc không đổi.
evidence: Cổng A `pass`; phạm vi, SHA-256 và kết quả đối chiếu từng trang ở `../results/04-optimization-transformer-blocks/adam/adam.research.md`.

## Methodology questions

### Q-007 — Technical reports rất dài: "đọc toàn bộ kể cả appendix" có khả thi không?

status: open
priority: medium
related_papers: P11.5, P11.10, P11.11, P15.2 (và các technical report khác)
notes: `prompt.md` yêu cầu đọc toàn bộ. Chưa có decision về giới hạn. Mặc định: đọc toàn bộ; nếu không thể, ghi rõ phần chưa đọc trong header guide (không được đánh dấu đã đọc).
notes (2026-11-25): FACT: đã đối chiếu toàn bộ nguồn 75 trang của GPT-3 và 67 trang của T5, gồm phụ lục và hình; bằng chứng theo dải trang trong Research từng paper. Không đổi yêu cầu đọc toàn bộ với technical report khác.

### Q-008 — Vòng đọc 2+ có thuộc project không?

status: open
priority: low
related_papers: tất cả
notes: FACT: `prompt.md` là "vòng 1"; chưa có prompt vòng 2. Hiện ngoài phạm vi.

### Q-009 — Công cụ extract PDF

status: resolved (DEC-009)
priority: medium
related_papers: tất cả
notes: Dùng `scripts/paper_pdf.py` (PyMuPDF qua `uv`). Text extract mất ký hiệu toán → render trang để đọc công thức/figure.

### Q-012 — Định dạng và công cụ chuyển PDF → `.md`

status: resolved (DEC-012, DEC-013)
priority: high
related_papers: tất cả
notes: Người dùng đồng ý 2026-10-06. Một `paper.md` / paper + `figures/` trong `papers/<slug>/`; `scripts/paper_to_md.py` (arXiv → LaTeXML HTML giữ công thức; còn lại → pymupdf4llm). Chạy thật trên P1.1 (pdf), chạy thử trên P1.5 + P12.2 (html, bản sao tạm). Việc chia file cho technical report rất dài vẫn thuộc Q-007.

## Paper questions

### Q-010 — P1.1: loss nào (eq 8 MSE hay eq 9 MAP) được dùng cho kết quả MNIST?

status: open (đối chiếu lại 2026-11-25: PDF trang 9 trình bày MSE và MAP, trang 10–11 báo lịch và kết quả MNIST nhưng không chỉ định loss)
priority: low
related_papers: P1.1
notes: FACT: bảng cấu hình huấn luyện của bản viết lại giữ nguyên lưu ý paper không nói rõ loss đã dùng để báo kết quả MNIST. Chỉ đóng nếu có nguồn chính thức khác.

### Q-016 — Cổng A của Session 1 paper-vlm: khôi phục sai lệch LaTeXML

status: open (2026-11-30; cập nhật 2026-12-01)
priority: high
related_papers: V1.6, V1.7
notes: FACT: DINO, iBOT, DINOv2 và Registers đã qua cổng A (đủ trang, errata trong `scripts/paper_errata.json`, bằng chứng ở `.research.md`). Còn mở: ADE20K mất ánh xạ tác giả–cơ quan và nhóm cột; DINOv3 tách Bảng 9 mất tên model và phần fine-grained classification trỏ sai bảng. Bằng chứng PDF/Markdown và SHA-256 ở mục cổng A của từng `.research.md` trong `../paper-vlm/results/01-foundations-patch-features/`. Không dùng bản đang bị chặn cho Research.

## Comparison questions

### Q-011 — Những thành phần nào của LeNet-5 được giữ / thay thế trong AlexNet?

status: closed (2026-11-06, P1.1 và P1.2 được duyệt)
priority: medium
related_papers: P1.1, P1.2
notes: FACT: mục 8 của bản LeNet-5 viết lại so sánh weight sharing, subsampling và hàm tanh có tỉ lệ với các lựa chọn về sau. AlexNet giữ convolution dùng chung trọng số nhưng dùng overlapping max pooling, ReLU và softmax. Căn cứ: claim C4 của research LeNet-5 và trang 3–4 PDF AlexNet.
