# Changelog

## 2026-10-06 — Project Bootstrap

- Initialized research-guide-loop context từ `papers.md` + `prompt.md`.
- Created `overview.md` (stable context), `plan.md` (roadmap + tracker 135 entry / 134 paper duy nhất), `working.md`, `results.md` (rỗng — chưa có kết quả), `decisions.md` (DEC-001…008), `questions.md` (Q-001…009).
- Gán vai trò runbook cho `guide.md` (DEC-006).
- `papers.md`, `prompt.md` giữ nguyên.

## 2026-10-06 — P1.1 completed (M1)

- Hoàn thành guide P1.1: `../results/gradient-based-learning-applied-to-document-recognition.md` (đọc đủ 47 trang + appendix; công thức/figure chính đọc qua ảnh render).
- Thêm `scripts/paper_pdf.py` (fetch/extract/render PDF) + `guide.md` §8; DEC-009; đóng Q-009.
- Thêm Q-010 (loss dùng cho MNIST — paper không nói rõ), Q-011 (LeNet-5 vs AlexNet).
- `plan.md`: P1.1 `completed`, M1 `completed`; paper kế tiếp P1.2 (cần xác minh nguồn, Q-002).

## 2026-10-06 — Bulk paper download tooling

- Thêm `scripts/fetch_papers.py` (DEC-010): tải 134 paper duy nhất vào `papers/<slug>/`, tuỳ chọn arXiv source, `manifest.json`. Đã chạy thử 3 paper trên bản sao tạm.
- `scripts/paper_pdf.py` đổi sang đọc từ `papers/<slug>/paper.pdf` (bỏ lệnh tải riêng).
- Q-002, Q-003 chuyển từ HYPOTHESIS → FACT (URL không khớp title, đã kiểm tra trang arXiv abs). Thêm Q-012 (định dạng PDF → `.md`).

## 2026-10-06 — Link verification + README

- Kiểm tra toàn bộ 134 link: 128 arXiv qua arXiv API (title), 6 nguồn ngoài arXiv (tải PDF/HTML, đọc trang 1).
- 4 link sai/lệch: P1.2 (Q-002), P1.7 (Q-003), P3.7 (Q-013), P20.1 (Q-014) — đã ghi nguồn thay thế đã kiểm tra; chờ người dùng cho phép sửa `papers.md`.
- Q-005 (Section 17), Q-006 (title khác nhưng đúng paper) → resolved.
- Thêm `README.md` ở root `cv-legend/`.

## 2026-10-06 — Fix links (DEC-011)

- `papers.md` + `plan.md`: sửa link P1.2 (NeurIPS 2012), P1.7 (JMLR 2014), P3.7 (`1901.02860`); Q-002/Q-003/Q-013 resolved.
- P20.1 `blocked` (tạm dừng theo yêu cầu, Q-014 deferred); `fetch_papers.py` bỏ qua entry `blocked`.

## 2026-10-06 — AGENTS.md

- Thêm `AGENTS.md` ở root (Repository Guidelines cho AI assistant).

## 2026-10-06 — PDF → Markdown + layout folder theo paper (DEC-012, DEC-013)

- Thêm `scripts/paper_to_md.py`; `paper_pdf.py` chỉ còn `render`; `fetch_papers.py` không retry HTTP 4xx. Q-012 resolved.
- Tải + chuyển P1.1 → `papers/gradient-based-learning-applied-to-document-recognition/{paper.pdf, paper.md, figures/}`.
- Guide P1.1 chuyển sang `results/gradient-based-learning-applied-to-document-recognition/guide.md` + `figures/fig2-lenet5.png`.
- Cập nhật `guide.md` (§2 bước 2/4/5/7, §3 cấu trúc folder, §5, §8), `overview.md` (workflow cũ "lấy PDF từ link"), `plan.md`, `results.md`, `working.md`, README, AGENTS.md.

## 2026-10-06 — Dọn `paper.md` + khoá thư viện (DEC-014)

- `paper_to_md.py`: bỏ References; figure PDF cắt theo caption (`fig-NN.png`), hình HTML đặt tên theo caption. P1.1 chuyển lại: 41 ảnh rời → 34 figure + 1 table.
- Thêm `pyproject.toml` (pin: beautifulsoup4 4.15.0, markdownify 1.2.3, pymupdf 1.28.2, pymupdf4llm 1.28.2) + `uv.lock`; bỏ inline metadata trong `paper_to_md.py`, `paper_pdf.py`.

## 2026-10-06 — P1.1 đọc lại theo quy trình mới

- `paper_to_md.py`: ngắt dòng đoạn văn dài theo câu (trước đó nhiều dòng > 768 ký tự bị công cụ đọc cắt cụt). P1.1 chuyển lại.
- Guide P1.1 cập nhật từ `paper.md` + `figures/`:
  - Xem đủ công thức (1)–(27) và các figure trước đây chỉ đọc caption.
  - Nhúng 8 hình vào `results/.../figures/`.
  - Thêm ví dụ số của Fig 18, Fig 20 và Fig 25; eq 1 và eq 4; chi phí của LeNet-4 + Local/K-NN; mức giảm tương đối do tác giả tính; App B.
  - Sửa: công thức confidence nằm ở Sec X-C chứ không ở Fig 34; thêm 2 tham chiếu chéo sai số section.

## 2026-10-06 — P1.2 AlexNet hoàn thành

- Tải + chuyển P1.2 (engine pdf, 4 figure). `paper.md` mất cả 3 công thức hiển thị → đọc trên trang render 4, 6; Table 1–2 đối chiếu trang 7.
- Guide `../results/alexnet/guide.md` + 4 hình. Ghi 4 chỗ không nhất quán trong paper (input 224 vs conv1 55, số neuron conv1, "≤ 1% params mỗi lớp conv", Fig 2 bị cắt mép trong PDF gốc).
- Q-011 resolved. `plan.md`: P1.2 `completed`; paper kế tiếp P1.3.

## 2026-10-09 — Viết lại prompt cho người mới; xoá guide cũ (DEC-015)

- Phản hồi người dùng: guide quá phức tạp, người ít kiến thức AI/CV/LLM không hiểu; cần đơn giản, thân thiện, có ví dụ minh hoạ dễ hiểu.
- `prompt.md` viết lại: đối tượng người mới; nguyên tắc vàng (nói đơn giản → so sánh đời thường → ví dụ chạy qua cơ chế; ví dụ xuyên suốt; thuật ngữ giải thích tại chỗ; nhãn `[Ví dụ]`); cấu trúc mục 0–9 + Phụ lục (từ điển cho người mới).
- Xoá `results/alexnet/` và `results/gradient-based-learning-applied-to-document-recognition/`; P1.1, P1.2 → `planned`; `results.md` reset; `papers/` giữ nguyên.
- Cập nhật `guide.md` §4–§5, `overview.md`, `plan.md`, `working.md`, `decisions.md`, `questions.md` (Q-010, Q-011), README, AGENTS.md.

## 2026-10-09 — Chạy thử chuẩn mới trên P1.2 (AlexNet)

- Viết `../results/alexnet/guide.md` (+ 4 hình) theo `prompt.md` mới; đọc toàn bộ `paper.md`, đối chiếu công thức/bảng trên trang render 4–7.
- Phát hiện 3 chỗ không nhất quán trong paper (224 vs 55; 253.440 vs 290.400 nơ-ron tầng 1; "mỗi tầng conv ≤ 1% tham số" nhưng tầng 3 ≈ 1,5%), ghi ở "Đọc sâu hơn".
- P1.2 để `in_progress`, chờ người dùng review trước khi `completed`.

## 2026-10-15 — Đổi tên file guide; quy ước định dạng PDF (DEC-016)

- `results/alexnet/guide.md` → `results/alexnet/alexnet.md`; cập nhật đường dẫn trong `guide.md`, `plan.md`, `overview.md`, `working.md`, README, AGENTS.md. Các entry changelog cũ giữ nguyên đường dẫn lúc đó.
- Thử convert guide AlexNet sang PDF (15 trang A4), sửa 3 lỗi định dạng (code block lồng, sơ đồ quá rộng, thiếu chú thích hình); thêm quy ước vào `guide.md` §4–§5.

## 2026-10-15 — Viết lại P1.2 AlexNet thành 2 file (DEC-017)

- `results/alexnet/alexnet.md` (người mới) + `alexnet-deep.md` (đào sâu, kiểm toán). Sơ đồ kích thước vẽ lại (`fig2-simplified.png`, thay Fig 2 gốc bị cắt) + bảng kích thước qua các tầng.
- Sửa theo review: ví dụ pooling, ẩn dụ "khuôn dò" thay "kính lúp", giải thích phi tuyến/ReLU, "xuống núi trong sương", glossary đầy đủ, gợi ý tự kiểm tra, bỏ nội dung pipeline khỏi file chính.
- In thử PDF: 10 trang (người mới), 7 trang (đào sâu). Thử đổi thẻ `[Paper: …]` thành chú thích cuối: chạy được.

## 2026-10-15 — Thử template 2 file trên P1.5 ResNet (DEC-017)

- Tải + chuyển P1.5 (engine html, 7 hình); viết `../results/resnet/resnet.md` + `resnet-deep.md`; đổi 7 hình SVG sang PNG.
- Đối chiếu Bảng 3–6 với ảnh PDF trang 6–7; tự tính lại FLOPs và số tham số (khớp paper); phát hiện lỗi tham chiếu bảng do bản HTML ("Table 5" thay "Table 4", "Table 8 and 8").
- P1.5 để `in_progress`, chờ người dùng duyệt (làm ngoài thứ tự để thử paper khác loại). `prompt.md` chưa sửa.

## 2026-10-30 — Sửa AlexNet theo review lần 2 (DEC-017)

- `alexnet.md` cắt còn ~3.860 từ (bỏ bảng kích thước, rút mục 6–7, bỏ Fig 1); `alexnet-deep.md` viết lại thành bài phân tích độc lập (MAC vs tham số, thành phần còn/bỏ, so với Cireşan, diễn giải ablation 2 GPU, lưu ý torchvision); thêm `alexnet.audit.md`.
- Sửa lỗi: nhãn giải thích tanh, footnote 3, dropout 0,5, mean subtraction, G.1 (padding 2), ref [10]. Hình dùng số gốc của paper.
- `guide.md` §3, §4, §8 cập nhật cho layout 3 file (AlexNet). ResNet chưa đổi. `prompt.md` chưa sửa.

## 2026-10-30 — Publishing Standard: tách Research/Editorial, linter, renderer; làm lại AlexNet (DEC-018)

- `prompt.md` thay mới (template Overview/Deep Dive, văn phong, few-shot). `guide.md` §2–§5, §8 viết lại cho pipeline hai giai đoạn. Thêm `scripts/lint_guide.py`, `scripts/build_pdf.py`, `scripts/fonts/`, `markdown==3.8.2` (`pyproject.toml`, `uv.lock`).
- AlexNet làm lại: `alexnet.research.md` (cổng kiểm chứng đọc 12 nguồn ngoài: 17 claim verified, 3 unverified bị chặn), `alexnet-overview.md` (~1.830 từ, 5 trang), `alexnet-deep.md` (~2.970 từ, 7 trang), `lint-report.md` (0 error, 0 warn), hình tự vẽ `architecture.png` và `conv-filter.png`. Xoá `alexnet.md`, `alexnet.audit.md`, `fig2-simplified.png`, `fig3-first-layer-filters.png`.
- ResNet chưa làm lại; sửa hai link trong `resnet.md` trỏ tới file AlexNet đã đổi tên.

## 2026-11-02 — Patch 02: cân lại Overview và Deep Dive (DEC-019)

- `prompt.md` (template, phân loại tri thức textbook/external-claim/hypothesis, khung bốn bước, văn phong Deep Dive, hình và công thức), `guide.md`, README, AGENTS cập nhật. `lint_guide.py` thêm L-18…L-25 (đổi số ba luật phụ cũ thành L-26…L-28), `build_pdf.py` thêm công thức LaTeX (matplotlib mathtext), tách bảng theo hàng; `matplotlib==3.10.8` vào `pyproject.toml` và `uv.lock`.
- AlexNet chạy lại: research file thêm mục 6 (cơ chế, 3 giả thuyết), Overview 1.642 từ (5 trang), Deep Dive 3.188 từ (8 trang, 3 hình, 3 công thức hiển thị), lint 0 error 0 warn. Hình mới `params-vs-mac.png`, `two-gpu.png`, khôi phục Fig 3 từ `paper.pdf`.

## 2026-11-02 — Sửa AlexNet theo review, chạy thử chuẩn trên Attention Is All You Need (DEC-020)

- AlexNet: sửa 9 điểm review (Fig 3, bullet đầu bài, lặp chữ, dấu thập phân trong công thức, mục 7, giả thuyết weight decay, dãn dòng công thức inline, trang Thuật ngữ); PDF dựng lại (Overview 4 trang, Deep Dive 7 trang).
- `build_pdf.py`: lề công thức inline, giới hạn chiều cao hình, hình nổi lấp chỗ trống, heading 100 pt. `lint_guide.py`: tên công trình của L-25 lấy từ bảng đăng ký, đơn vị BLEU/F1/điểm cho L-21/L-25, `{,}` cho L-07. `prompt.md` bỏ các ràng buộc riêng của CNN.
- P3.2 chạy thử trọn pipeline: `papers/attention-is-all-you-need/`, `results/attention-is-all-you-need/` (research file, Overview, Deep Dive, lint-report, 5 hình, hai PDF). Chưa `completed`, chờ duyệt.

## 2026-11-02 — Mỗi paper một tài liệu: gộp Overview và Deep Dive (DEC-021)

- `prompt.md` §9 (quy tắc gộp, skeleton, kiểm kê), `guide.md` (bước 7b, layout `_sources/`), README, AGENTS cập nhật. Thêm `scripts/merge_check.py` (kiểm kê, đối chiếu, merge-report); `lint_guide.py` có kind `doc`; `build_pdf.py` dựng `<slug>.pdf`.
- AlexNet gộp thử: `alexnet.md` (4.958 từ, 96% tổng hai nháp), `alexnet.pdf` (11 trang), `alexnet-merge-report.md` (231 mục: 213 GIỮ, 4 GIỮ có sửa câu nối, 11 GỘP, 3 BỎ link chéo; không số lạ); hai nháp và hai PDF cũ chuyển vào `results/alexnet/_sources/`.

## 2026-11-03 — Lô năm paper đầu của Section 1 và `final_result/` (DEC-022)

- P1.1 LeNet-5 (`gradient-based-learning-applied-to-document-recognition`), P1.3 VGG, P1.4 GoogLeNet (`inception-googlenet`), P1.5 ResNet (viết lại từ đầu): research file, hai nháp, gộp một tài liệu, lint 0 error, PDF 14, 11, 11 và 12 trang. Hình tự vẽ cho paper không có hình (VGG) và hình biểu đồ cho cả bốn.
- `final_result/paper_explain/` (AlexNet, LeNet, VGG, GoogLeNet, ResNet) và `final_result/paper_original/` (paper gốc cùng tên).
- `merge_check.py`: chuẩn hoá "mục N" không phân biệt hoa thường; câu rào `GỘP` được tính là đã xử lý và liệt kê để đọc lại. `build_pdf.py`: chuẩn hoá `\mathbf x` thành `\mathbf{x}`.
- Q-010: kiểm lại, paper không nói rõ. Q-011: trả lời bằng bảng LeNet-5 và AlexNet ở mục 8 của tài liệu P1.1.

## 2026-11-04 — Viết thẳng một tài liệu hai lớp (DEC-023)

- Bỏ quy trình hai bản nháp rồi gộp cho paper mới. Mỗi mục đi từ vấn đề cơ bản (lớp nền) đến phân tích sâu (lớp phân tích); `prompt.md` §3, §4, §5, §7, §9 viết lại, `guide.md` bước 7 đến 9 và checklist, AGENTS, README cập nhật.
- `lint_guide.py`: thêm L-29 (mục mở bằng đoạn nền), L-21 kind `doc` (số ablation ở đoạn mở đầu), giới hạn ví von 2. `merge_check.py` chỉ còn cho năm paper của DEC-022.
- Năm tài liệu hiện có giữ nguyên.

## 2026-11-04 — Thư mục nhóm theo section (DEC-024)

- `results/` và `papers/` chia thành 20 thư mục nhóm `01-cnn-deeplearning` … `20-multimodal-foundation-models` (theo section của `papers.md`); 5 paper của Section 1 và `attention-is-all-you-need` được chuyển vào nhóm của mình. Script tìm folder từ slug qua `plan.md`.
- Đường dẫn trong các file hướng dẫn, state và research file cập nhật; `final_result/` giữ phẳng.

## 2026-11-04 — Section 1: P1.6 đến P1.14 (DEC-023)

- Chín paper viết một lần theo DEC-023, mỗi paper có `<slug>.research.md`, `<slug>.md`, `<slug>.pdf`, `lint-report.md`, `figures/` trong `results/01-cnn-deeplearning/`: BatchNorm, Dropout, DenseNet, ResNeXt, SENet, MobileNets, MobileNetV2, EfficientNet, ConvNeXt. Lint 0 error cả chín; PDF 10 đến 12 trang; đã xem từng PDF dưới dạng ảnh.
- Số tham số, FLOPs hoặc MAdd được tính lại bằng script cho DenseNet, ResNeXt, SENet, MobileNetV2, EfficientNet (hệ số φ) và ConvNeXt, đối chiếu với paper và bảng torchvision.
- Chỗ không nhất quán trong paper gốc được ghi ở research file §3 và mục 7 của tài liệu: MobileNets (Table 2 ô Conv 3×3, Table 14), MobileNetV2 (19 so với 17 tầng bottleneck, Table 3 ô 7×7), Dropout (TIMIT, max-norm), EfficientNet (số ở Sec 1, Table 2, 4, 7), ConvNeXt (FLOPs Table 1, Table 8).
- `final_result/paper_explain/` và `final_result/paper_original/` có 14 file mỗi thư mục. `plan.md`: P1.6 đến P1.14 `in_progress`, chờ duyệt (DEC-022).
- Không đổi script.

## 2026-11-06
- Tải đủ `papers/`: 134 paper (133 qua `fetch_papers.py --arxiv-src` + P20.1), 0 failed; kiểm tra tiêu đề 133 file: 0 lệch.
- P20.1: link arXiv sai → blog post LLaVA-NeXT (DEC-025), `papers.md` và `plan.md` sửa khớp; `blocked` → `planned`.
- Chuyển Section 2 (P2.1 đến P2.11) sang `paper.md` + `figures/`: 10 paper qua LaTeXML HTML, P2.11 qua pdf (12 ảnh nhỏ bị bỏ, cần đối chiếu công thức với trang render). 

## 2026-11-06 — Sửa độ dễ hiểu 14 tài liệu Section 1
- Review câu chữ và bậc thang đơn giản → phức tạp cho 14 tài liệu (P1.1 đến P1.14); mỗi tài liệu 49–63 phát hiện (P1 3–12, P2 24–44, P3 9–18). Điểm tự chấm trước khi sửa: 3 đến 3,5/5 cho cả hai tiêu chí.
- Sửa cả 14 `<slug>.md` theo review: viết lại §2 từ vấn đề cơ bản, định nghĩa thuật ngữ và ký hiệu trước khi dùng, đoạn nền không còn siêu tham số, tách câu dài, thống nhất thuật ngữ, bỏ fact lặp, sửa các câu dễ hiểu sai (AlexNet "giảm 3 lần", ResNeXt 32×4d/64×4d, MobileNetV2 "hạn chế", VGG "mô hình đơn tốt nhất", ConvNeXt hai số cho ConvNeXt-T, SENet baseline thiếu cấu hình, Dropout 2,7% → 1,7%).
- Mỗi research file thêm 9 đến 17 mục `textbook` cho các định nghĩa mới; không đổi số nào. Gỡ claim không có nguồn: DenseNet ("264 tầng"), ResNeXt (dòng DenseNet), MobileNet (2 câu), SENet (1 câu), VGG (đoạn torchvision).
- Lint: 14/14 0 error; còn warn L-15 (quá ngân sách từ) ở LeNet 8.023, ResNet 6.156, BatchNorm 6.111, GoogLeNet 5.804, ConvNeXt 5.547 vì thêm lớp nền; L-25 ở DenseNet, EfficientNet, SENet. PDF dựng lại, đã xem từng trang; `final_result/paper_explain/` cập nhật 14 file (10–16 trang).
- Năm tài liệu DEC-022 (LeNet, AlexNet, VGG, GoogLeNet, ResNet) đã đổi nên `merge_check.py` không còn áp dụng; `_sources/` và `*-merge-report.md` giữ làm lịch sử.

## 2026-11-06 — `final_result/` chia theo nhóm section (DEC-027)
- `final_result/paper_explain/<Tên>.pdf` và `final_result/paper_original/<Tên>.pdf` chuyển thành `.../<NN-group>/<Tên>.pdf` (14 file mỗi thư mục, nhóm `01-cnn-deeplearning`). Đã so byte với `results/` và `papers/`. Không đổi script.
- Tạo sẵn 20 thư mục nhóm (`01-…` đến `20-…`) rỗng trong `paper_explain/` và `paper_original/`; các section 2–20 điền dần khi paper xong.
- Chuyển nốt Section 3 đến 20 (`paper_to_md.py --all`, 134/134 có `paper.md`, 0 lỗi, ~2,4 giờ). Adam (P4.1): bản HTML arXiv chỉ là trang nhúng PDF → chuyển lại bằng `--engine pdf`.

## 2026-11-06 — Section 1 completed
- Người dùng duyệt 14 tài liệu Section 1 (P1.1 đến P1.14) sau đợt review độ dễ hiểu; `plan.md` → `completed`, M1 completed, `results.md` thêm 14 dòng. Q-011 đóng. Paper kế tiếp: P2.1 (R-CNN).
- MobileNetV2: rút gọn một bullet 36 từ (warn L-17), dựng lại PDF, lint 0 error 0 warn; chép lại vào `final_result/`.

## 2026-11-10 — Sửa văn phong và khả năng đọc độc lập (DEC-028)

- Sửa 14 guide Section 1 và hai bản nháp Transformer theo review: khớp kích thước, điều kiện công thức, diễn giải xác suất, metric, phạm vi chi phí và các kết luận quá mạnh; bổ sung lời giải nghĩa tại chỗ. Giữ nguyên số liệu thí nghiệm và chỗ nguồn không nói rõ.
- Bỏ mã Sec/Table/Fig/Eq/Appendix khỏi publish; thay bằng mô tả tự đủ, giữ vị trí gốc trong research. Sửa cả legend biểu đồ VGG và nhãn trục biểu đồ ResNet.
- Dựng 16 PDF, lint 0 error; đã xem 186 trang. Sửa phân số BN chạm dòng và bảng Transformer bị tách thành phần quá ngắn. Cảnh báo còn lại có lý do trong từng lint-report.
- Cập nhật 14 PDF giao cuối, SHA-256 trùng bản `results/`; không đổi paper gốc và không đưa nháp Transformer vào bản giao cuối. Cập nhật `guide.md` và DEC-028; giữ nguyên `prompt.md`, `papers.md` và trạng thái các paper.


## 2026-11-11 — Đồng bộ trực tiếp prompt với DEC-028

- Người dùng cho phép sửa `prompt.md`: thay chỉ dẫn tham chiếu nguồn cũ trong Editorial, mẫu caption và khối prompt editor; bỏ mã vị trí nguồn trong các ví dụ. Bản explain phải giải thích tại chỗ, không đòi mở paper gốc.
- Giữ vị trí nguồn trong research, tham chiếu nội bộ rõ đích và nội dung hình gốc; rà cả chữ trong hình tự vẽ. Không đổi số liệu thí nghiệm, cấu trúc bài hay mã linter.
- Đồng bộ `guide.md`, `working.md` và bổ sung thực thi DEC-028; bỏ chỉ dẫn ghi đè tạm thời và mẫu caption cũ còn sót trong bài học workflow.
- Kiểm tra đạt: Markdown render đủ 9 mục, 6 bảng, 4 code block; khối editor tách riêng vẫn chứa quy tắc mới; 8 mục ví dụ không còn mã vị trí nguồn đánh số. Research vẫn giữ nhãn nguồn. Ghi rõ đây là bước biên tập bắt buộc, chưa có kiểm tra tự động trong linter.

## 2026-11-11 — Sửa converter và tạo lại corpus (DEC-029)

- Sửa chuyển đổi HTML cho ảnh trong bảng, rowspan/bảng lồng, footnote, listing, số phương trình, lớp phủ SVG và TeX; thêm errata FPN/DETR có kiểm tra số lần khớp và cảnh báo tự động.
- SAM chuyển sang arXiv 2304.02643 với source đầy đủ; đã xem trang tiêu đề, Markdown dùng html và có phụ lục. Giữ nguyên công thức DETR vì PDF cũng viết như vậy.
- Smoke bản sao 13 paper đạt 31/31 tiêu chí; tạo lại toàn corpus: 134 ok, 0 failed. Rào chắn khôi phục Adam về bản cũ do engine đổi ngoài dự kiến (Q-015).
- Quét phát hiện thêm pipe/code và toán display trong ô, cùng lỗi cắt nhầm nội dung sau bibliography; sửa tận gốc, smoke 3 paper rồi tạo lại riêng 11 paper: 11 ok. Quét cuối không còn cảnh báo lệch cột, ảnh chưa nhúng hay errata không khớp; URL dry-run hợp lệ.
- Evidence DEC-029 giữ danh sách 27 paper có tham chiếu mơ hồ và giới hạn 12 ảnh GPT-3 HTTP 404 đã có từ trước. Cập nhật runbook và working; không đổi guide đã xuất bản hoặc trạng thái paper.

## 2026-11-13 — Hai cổng kiểm chứng với paper gốc (DEC-030)

- Thêm cổng A kiểm toàn bộ bản extract trước Research và cổng B kiểm toàn bộ bản giải thích trước lint/build: mọi số liệu, câu văn, tư tưởng, cơ chế, đóng góp, giới hạn và ý nghĩa nghiên cứu.
- Bằng chứng đối chiếu lưu trong research, có vị trí nguồn, phạm vi, sai lệch/cách sửa và kết luận; chưa xác minh đủ thì không đi tiếp. Sửa nguồn/nội dung/hình phải kiểm lại; lint sạch không thay kiểm chứng ngữ nghĩa.
- Đồng bộ runbook, Definition of Done, quy tắc giao PDF, README, overview, working và hướng dẫn agent. Không tự chứng nhận lại paper cũ, không đổi code, `prompt.md`, `papers.md` hoặc trạng thái paper.
- Smoke Markdown 7 tài liệu đạt: bảng không lệch cột, đủ 12 bước theo đúng thứ tự và hai cổng có mặt trong Definition of Done/các sơ đồ workflow. Đây là kiểm tra tài liệu workflow, không phải chứng nhận lại nội dung paper.

## 2026-11-13 — Bắt đầu lô ba paper đầu nhóm 2; bàn giao R-CNN

- FACT: người dùng yêu cầu P2.1 R-CNN, P2.2 Fast R-CNN, P2.3 Faster R-CNN. Theo dõi lần lượt trong `plan.md`; Research/Editorial của các paper được chuẩn bị độc lập.
- FACT: R-CNN có research với cổng A/B pass và fingerprint, tài liệu một lần viết theo template, ba hình, lint 0 error; PDF 12 trang đã xem đủ và đối chiếu bảo toàn chữ/số/công thức. Cặp bản gốc/bản giải thích đã chép vào nhóm 02 của `final_result/`, SHA-256 khớp.
- FACT: các bất nhất nguồn R-CNN được ghi trong research, không sửa tay bản trích xuất hoặc tự đổi số. Không có câu hỏi liên quan đang mở cần đổi trong `questions.md`; không sửa instruction layer hay converter.

## 2026-11-13 — Bàn giao Fast R-CNN

- FACT: cổng A và B pass; 9 hình, lint 0 error và 7 warn có lý do. PDF 14 trang đã xem toàn bộ, kiểm công thức/dấu/số trong hình và bảo toàn 5.908 token văn bản, chỉ đổi vị trí nguyên caption do dàn trang.
- FACT: cặp Fast R-CNN.pdf đã chép vào final_result nhóm 02, hash khớp; tracker chuyển sang Faster R-CNN. Sửa ký pháp mathtext `\geq`, không thay công thức. Không đổi code hoặc instruction layer.

## 2026-11-13 — Hoàn tất lô ba paper đầu nhóm 2

- FACT: Faster R-CNN qua cổng A/B hiện hành, lint 0 error và 6 warn có lý do; PDF 14 trang đã xem đủ và bảo toàn 6.468 token văn bản. Bảy hình, công thức và các bảng VOC/COCO được kiểm riêng; cặp Faster R-CNN.pdf đã chép vào final_result nhóm 02, SHA khớp.
- FACT: tạo lại extract Faster bằng converter hiện có để khôi phục footnote affiliation/email tác giả; chỉ thêm năm dòng, giữ nguyên nội dung cũ và sáu hình. Không sửa tay extract, không đổi converter/errata hoặc instruction layer.
- FACT: bỏ các claim ngoài chưa đọc đúng nguồn gốc, không dùng “theo paper” để vượt gate; sửa giới hạn suy luận thống kê và AP tại IoU cao. Đọc README mã chính thức bổ sung độ lệch chuẩn ZF, nguồn proposal bước cuối và phân biệt bản MATLAB/Python.
- FACT: P2.1–P2.3 có research, một tài liệu tiếng Việt và PDF lần lượt 12/14/14 trang; tracker ghi 17 guide đã bàn giao. Không có câu hỏi liên quan đang mở cần đổi trong questions.md. P2.4 YOLO là paper kế tiếp, chưa bắt đầu.

## 2026-11-17 — Biên tập câu chữ P2.1–P2.3

- FACT: người dùng yêu cầu sửa câu chữ cho dễ hiểu ở ba bản giải thích R-CNN, Fast R-CNN, Faster R-CNN, không đổi số liệu. Tập con số của mỗi bản trùng bản trước; công thức giữ nguyên từng ký tự.
- FACT: R-CNN viết lại phần lớn câu (bỏ lối rào phủ định, định nghĩa thuật ngữ ở lần đầu, đổi "khung" thành "hộp"); Faster R-CNN định nghĩa objectness/cls/reg/scale, đổi "lớp" (layer) thành "tầng", tách đoạn dài, vẽ lại `training-schemes.png` cho khớp thuật ngữ; Fast R-CNN sửa 25 dòng và bỏ phần lặp trong H1.
- FACT: sửa một câu sai nghĩa có sẵn ở Faster R-CNN: baseline Fast R-CNN chạy lại chỉ cao hơn công bố gốc về AP50, còn AP tương đương (paper.md L460).
- FACT: recheck cổng B ghi trong research từng paper, lint 0 error, PDF 11/14/14 trang đã xem đủ, ba bản explain trong final_result nhóm 02 đã làm mới. Không đổi status, code, `prompt.md` hay `papers.md`.

## 2026-11-17 — Bàn giao YOLO, U-Net và FPN

- FACT: hoàn thành P2.4–P2.6 với research, bản giải thích tiếng Việt một lần viết, bằng chứng cổng A/B hiện hành và hình có nguồn. PDF lần lượt 11/10/10 trang đã xem đủ; lint cả ba 0 error, riêng U-Net còn một cảnh báo câu 36 token có lý do chấp nhận.
- FACT: so văn xuôi Markdown/PDF sau chuẩn hóa Unicode cho 5.162/4.697/4.695 token, không thiếu/thừa; công thức và hình được kiểm trực quan riêng. Sáu bản PDF giao cuối trong nhóm 02 khớp byte với nguồn và kết quả.
- FACT: cổng A FPN phát hiện thêm tham chiếu HTML sai ở câu “orthogonal advantage”: PDF p6 trỏ Table 2(a), không phải Table 3(a). Bổ sung erratum count 1, tạo lại P2.6 bằng converter hiện có: 1 ok/0 failed; tổng 24 sửa tham chiếu và bảy link Table 3 còn lại đã đối chiếu. Không đổi PDF nguồn hoặc sửa tay extract.
- FACT: ghi rõ lỗi dấu âm vốn có trong energy U-Net; không gán thành lỗi converter hay kết luận phần mềm tác giả sai. Không sửa `prompt.md`, `papers.md` hoặc nội dung các guide khác. Không có câu hỏi liên quan đang mở cần đổi trong `questions.md`; không phát sinh quyết định mới.
- FACT: tracker ghi 20/134 guide đã bàn giao, nhóm 2 đạt 6/11; paper kế tiếp P2.7 RetinaNet chưa bắt đầu.

## 2026-11-17 — Bàn giao RetinaNet

- FACT: P2.7 có cổng A/B pass với toàn văn, hai phụ lục và tám hình trích xuất đã kiểm; lint 0 error/0 warn, PDF 10 trang đã xem đủ. Smoke bảo toàn 4.900 token văn xuôi không thiếu/thừa; đạo hàm focal loss khớp finite differences trên 10 cặp logit/nhãn.
- FACT: cặp RetinaNet.pdf trong final_result nhóm 02 khớp byte nguồn/kết quả; nhóm 2 đạt 7/11. Tiếp tục Mask R-CNN và DeepLabv3+ trong lô người dùng yêu cầu; không sửa code hoặc instruction layer.

## 2026-11-17 — Hoàn tất lô RetinaNet, Mask R-CNN và DeepLabv3+

- FACT: P2.8/P2.9 có Research, bản giải thích tiếng Việt, cổng A/B hiện hành và PDF 12/12 trang đã xem đủ. Lint cả hai 0 error; còn 2/3 warn L-25 có lý do theo đúng ngữ cảnh so sánh của paper. RetinaNet đã bàn giao 10 trang trong cùng lô.
- FACT: smoke phép tính Mask R-CNN và mô phỏng 1000 vật thể, seed 20260117 khớp số làm tròn; phép tính thành phần DeepLabv3+ khớp sổ nghiên cứu. Đã phân biệt MAC/Multiply-Adds với độ trễ, train/eval output stride, val/test, dữ liệu bổ sung và giả định tái dùng res5 ở C4.
- FACT: sửa attribution của G-RMI keypoint thành Papandreou và cộng sự (reference 32), không nhầm với hệ detection của Huang (reference 21); bỏ các khẳng định số lần chạy và độ chắc chắn thống kê mà nguồn không nêu.
- FACT: kiểm bảo toàn văn xuôi Markdown/PDF được 5.428/5.264 token, không thiếu/thừa; hình và công thức được kiểm trực quan riêng. Sáu PDF cuối của lô khớp byte với nguồn/kết quả. Nhóm 2 đạt 9/11, toàn dự án 23/134, paper kế tiếp P2.10 DETR chưa bắt đầu.
- FACT: không sửa code, `prompt.md`, `papers.md` hoặc guide khác; không có câu hỏi liên quan đang mở cần đổi trong `questions.md`, không phát sinh quyết định mới.

## 2026-11-20 — Hoàn tất nhóm 2: DETR và Segment Anything

- FACT: P2.10 và P2.11 có Research, bản giải thích tiếng Việt, cổng A/B hiện hành (SHA-256 nguồn và bản giải thích ghi trong research) và PDF 17/18 trang đã xem đủ. Lint cả hai 0 error; còn L-15 (7.704 và 9.159 từ, vượt ngân sách mềm) và 3 warn L-25 ở SAM, đều có lý do chấp nhận trong `lint-report.md`.
- FACT: cổng B sửa các câu vượt nguồn: DETR (chênh sin và học được là 1,0 AP, không 0,4; lệch số thân bài và bảng được nêu rõ), SAM (thang chấm người 1–10 đo riêng trên LVIS, không ghép với AP COCO; bỏ hai số OVIS của chú thích phụ lục mâu thuẫn với kiểm định và thân bài). Không thêm erratum, không đổi code, `prompt.md` hay `papers.md`.
- FACT: smoke bảo toàn văn xuôi Markdown/PDF (NFKC) không thiếu token: 7.982 (DETR), 9.549 (SAM). Các cặp PDF trong final_result nhóm 02 khớp byte với nguồn/kết quả. Nhóm 2 đạt 11/11, toàn dự án 25/134; paper kế tiếp P3.1 chưa bắt đầu.
- FACT: `build_pdf.py` chạy lại lint và đặt trường Vòng của `lint-report.md` về 1/3; agent chạy lại `lint_guide.py --round N` sau build để giữ số vòng đúng.

## 2026-11-25 — Bàn giao Transformer

- FACT: P3.2 đã qua cổng A/B. Tạo lại extract để sửa điểm neo erratum chú thích tác giả, không đổi PDF nguồn hay tám hình trích xuất; kiểm ConvS2S đúng bản v2 và giữ rõ bất nhất 41,8/41,0 BLEU Anh–Pháp trong nguồn.
- FACT: bản giải thích duy nhất có 5 hình, lint 0 error/1 warn có lý do. Đã xem đủ 11 trang, không mất chữ/số trong 4.202 token so khớp, kiểm hình và công thức riêng. Cặp `Transformer.pdf` nhóm 03 khớp từng byte; cặp nháp cũ đã lưu ngoài thư mục xuất bản.
- FACT: bổ sung P3.1 và P3.3 đã bàn giao trước đó vào index. Nhóm 03 đạt 3/9; paper kế tiếp là P3.4 GPT-2. Không đổi `papers.md`, `prompt.md` hoặc mã converter.

## 2026-11-25 — Đánh số PDF đã bàn giao theo năm xuất bản (DEC-032)

- FACT: Đổi tên 28 cặp PDF ở nhóm 01–03 thành `<n>-<Tên>.pdf`; paper gốc và bản giải thích có cùng số. Đã so SHA-256 trước/sau cho đủ 56 file. Không đổi nội dung PDF hoặc thứ tự xử lý trong backlog.

## 2026-11-25 — Bàn giao GPT-2

- FACT: P3.4 qua cổng A/B sau phục hồi công thức, footnote và 12 bảng mà bộ tách PDF làm mất định dạng. PDF giải thích 10 trang đã xem đủ, 0 error/0 warn; cặp `4-GPT-2.pdf` đúng SHA. Nhóm 03 đạt 4/9; paper tiếp theo P3.5.

## 2026-11-25 — Bàn giao GPT-3 và T5

- FACT: P3.5 và P3.6 qua hai cổng nguồn. GPT-3 phục hồi 12 panel từ đúng archive v4 đã đối chiếu PDF; T5 phục hồi sentinel và giữ rõ các ô số mâu thuẫn giữa bảng chính và phụ lục. Smoke hai engine ngoài phạm vi sửa: extract và hình LeNet/ResNet không đổi byte.
- FACT: hai bản giải thích đều 15 trang và đã xem đủ; lint 0 lỗi, mỗi bản có 1 cảnh báo L-15 có lý do. PDF giữ đủ 6800/7602 token văn bản tương ứng (không tính công thức và hình, đã kiểm riêng). Nhóm 03 đạt 6/9; tiếp theo P3.7 Transformer-XL.

## 2026-11-25 — Chuẩn Explain: dạy lại trước khi đào sâu (DEC-033)

- FACT: cập nhật chuẩn giọng văn và workflow: giữ tên kỹ thuật tiếng Anh, giải thích bằng ví dụ trước khi gọi tên, đánh dấu phần phân tích, kiểm dạy lại trước cổng B. Không chỉnh các paper đã có.

## 2026-11-25 — Viết lại LeNet-5, AlexNet và VGG

- FACT: P1.1–P1.3 được viết trực tiếp thành một bản tiếng Việt theo DEC-030/033; cổng A/B và kiểm dạy lại đều đạt. Khôi phục công thức và ký hiệu bị mất ở LeNet-5/AlexNet; sửa định dạng bảng VGG sau khi chốt PDF arXiv v6.
- FACT: đã xem đủ 17/17/16 trang; lint 0 lỗi với 55/34/16 cảnh báo có lý do. Bàn giao lại `1-LeNet.pdf`, `2-AlexNet.pdf` và `4-VGG.pdf`; các PDF nguồn không đổi.

## 2026-11-25 — Viết lại GoogLeNet, ResNet và Dropout

- FACT: P1.4, P1.5 và P1.7 được viết trực tiếp thành một bản tiếng Việt mỗi paper; kiểm dạy lại và cổng A/B đạt. Sửa tám tham chiếu bảng và khôi phục bảng định vị ResNet; khôi phục công thức, ô bảng và crop riêng Fig 10/11 của Dropout sau đối chiếu PDF.
- FACT: xem đủ 9/13/10 trang; lint 0 lỗi, cảnh báo 4/4/0 có lý do. Bàn giao lại `5-GoogLeNet.pdf`, `7-ResNet.pdf`, `3-Dropout.pdf`; ba PDF gốc khớp byte với bản nguồn. Tiếp tục P3.7.

## 2026-11-25 — Viết lại Batch Normalization

- FACT: P1.6 qua kiểm dạy lại và hai cổng nguồn. Khôi phục hai thuật toán và tham chiếu đường accuracy bị sai trong LaTeXML; giữ rõ các kích thước mâu thuẫn trong phụ lục Inception.
- FACT: lint 0 lỗi/0 cảnh báo, đã xem đủ 9 trang. Bàn giao `6-BatchNorm.pdf`; bản gốc không đổi. Bảy paper P1.1–P1.7 đã qua workflow DEC-030/033.

## 2026-11-30 — Viết lại lời văn ResNeXt, SENet và MobileNets

- FACT: biên tập Markdown của P1.9–P1.11 theo DEC-033, dùng ví dụ cụ thể trước thuật ngữ và tách lớp nền khỏi phân tích. Ghi lượt tự kiểm dạy lại trong từng research file; giữ số liệu, công thức khối và hình.
- FACT: theo phạm vi người dùng yêu cầu, không kiểm lại bản trích xuất (cổng A) hay làm lại Research, không xác nhận cổng B. Không cập nhật lint, PDF hoặc trạng thái bàn giao cũ.

## 2026-11-30 — Xác nhận cổng A/B và bàn giao lại P1.9–P1.11

- FACT: đối chiếu ResNeXt, SENet, MobileNets với các PDF gốc, ghi bằng chứng và SHA-256 ở từng research. Tái sinh HTML 3 ok/0 failed: 16/7/3 errata cho tác giả, ô ghép, nhấn mạnh và cấu trúc bảng; toàn bộ hình trích không đổi byte.
- FACT: kiểm dạy lại và cổng B đều đạt. Tách thời gian chạy khỏi FLOPs, đúng phạm vi crop và baseline; giới hạn kết luận về excitation ở SENet; tách số paper khỏi số tính lại và giữ chỗ nguồn mâu thuẫn ở MobileNets.
- FACT: lint 0 lỗi cả ba, các cảnh báo có lý do trong từng báo cáo. Đã xem 12/12/13 trang theo thứ tự P1.9–P1.11 và đối chiếu 5.674/6.338/6.707 token văn bản. Thay ba PDF giải thích trong `final_result` bằng bản mới; từng file khớp byte bản build, ba PDF gốc không đổi.

## 2026-11-30 — Đồng bộ tracker DenseNet

- FACT: ghi nhận bản P1.8 viết lại ngày 2026-11-25: cổng A/B và kiểm dạy lại đạt, lint 0 lỗi/2 cảnh báo có lý do, đã xem đủ 12 trang. Đối chiếu SHA-256 xác nhận PDF bàn giao trùng bản build; không thay PDF.

## 2026-11-30 — Khởi tạo project `paper-vlm`

- FACT: thêm `research-guide-loop/paper-vlm.md` (19 paper: 15 của người dùng và 4 nền bổ sung sau khảo sát), tracker `paper-vlm/plan.md` chia 3 session và chế độ `CV_PROJECT` trong các script (DEC-034). Tải 19 nguồn vào `paper-vlm/papers/<NN-group>/<slug>/`; tạo sẵn `results/<NN-group>/` và `paper-vlm-result/` cho từng session; khảo sát ở `paper-vlm/survey.md`.

## 2026-11-30 — Bàn giao lại MobileNetV2, EfficientNet và ConvNeXt

- FACT: P1.12–P1.14 đã qua hai cổng nguồn và kiểm dạy lại. Khôi phục ký hiệu/cross-reference MobileNetV2, dòng công bố và nhấn mạnh trong bảng EfficientNet, tác giả/bảng/số mũ và ảnh lộ trình ConvNeXt từ PDF gốc đã chốt SHA-256.
- FACT: lint 0 lỗi cả ba, các cảnh báo có lý do trong từng báo cáo. Đã xem đủ 14/16/18 trang và đối chiếu 6.969/7.390/9.773 token văn bản. Ba PDF tiếng Việt trong `final_result` khớp từng byte với bản build; ba PDF gốc không đổi.
- FACT: đợt viết lại Section 1 theo DEC-030/033 đạt 14/14; quay lại P3.7 Transformer-XL.

## 2026-11-30 — Trích xuất và kiểm cổng A Session 1 paper-vlm

- FACT: sinh 7 bản Markdown nguồn; ViT qua cổng A sau khi sửa tham chiếu và phục hồi hai đồ thị từ PDF. V1.2–V1.7 chưa qua vì có sai lệch xác định được; bằng chứng lưu theo từng paper (Q-016). Không viết hay build bản giải thích.

## 2026-12-01 — Cổng A iBOT, DINOv2, Registers (paper-vlm)

- FACT: đối chiếu toàn bộ 29/32/21 trang với PDF gốc và sửa extraction bằng errata (117/48/46 mục trong `scripts/paper_errata.json`): tham chiếu bảng/hình, tác giả, Algorithm 1 iBOT, chữ đậm/gạch dưới trong bảng, hình cắt từ PDF. Cả ba `pass`; V1.6 ADE20K và V1.7 DINOv3 vẫn `fail`. Chưa mở Research/Editorial.

## 2026-11-30 — Viết lại R-CNN, Fast R-CNN và Faster R-CNN

- FACT: P2.1–P2.3 dùng chung ví dụ chú chó để lần theo ba thay đổi: đọc từng vùng, dùng chung bản đồ đặc trưng, rồi tạo vùng ngay trên bản đồ đó. Kiểm dạy lại đạt; cổng A giữ hiệu lực với nguồn/trích xuất đã chốt, cổng B đối chiếu phần viết lại với PDF nguồn và truy vết nội dung giữ nguyên.
- FACT: lint 0 lỗi cả ba, cảnh báo 3/11/7 có lý do. Đã xem đủ 11/14/14 trang; PDF giải thích bàn giao khớp bản build, ba PDF gốc không đổi. Lô tiếp theo của đợt viết lại nhóm 02 bắt đầu ở P2.4 YOLO.

## 2026-11-30 — Thống nhất thuật ngữ bounding box ở P2.1–P2.3

- FACT: theo phản hồi người dùng, dùng `bounding box`, giải thích bằng hình chữ nhật bao quanh vật thể ở lần đầu; giữ `proposal` và `anchor` là hai khái niệm riêng. Cập nhật cả nhãn trục hình anchor tự vẽ; không đổi số liệu, công thức hay hình gốc.
- FACT: kiểm dạy lại và kiểm lại cổng B đạt; lint 0 lỗi; đã xem đủ 11/14/14 trang và thay ba PDF bàn giao. Các PDF nguồn không đổi.

## 2026-11-30 — Sửa trích xuất DINO và kiểm lại cổng A

- FACT: V1.2 giữ một phụ lục đúng phiên bản, phục hồi số trích dẫn và hai dòng code bị mất, thay panel HTML rời bằng 13 ảnh PDF đã chốt. Đối chiếu đủ 21 trang; DINO qua cổng A. Chưa viết bản giải thích.

## 2026-12-01 — Viết lại YOLO, U-Net và FPN

- FACT: YOLO theo ảnh chó và xe đạp từ gán ô đến lọc trùng; U-Net theo hai tế bào sát nhau để tách việc tô pixel và giữ khe; FPN theo biển báo và xe buýt để phân biệt cỡ anchor của RPN với level đọc RoI của detector. Ba bài đạt kiểm dạy lại và cổng A/B.
- FACT: lint 0 lỗi, lần lượt 1/14/1 cảnh báo có lý do; đã xem đủ 11/13/13 trang. Ba PDF giải thích bàn giao khớp bản build, ba PDF gốc không đổi. Nhóm 02 đã viết lại 6/11 bài; nếu tiếp tục, bắt đầu từ P2.7 RetinaNet.

## 2026-12-01 — Viết lại RetinaNet, Mask R-CNN và DeepLabv3+

- FACT: RetinaNet theo xe đạp bị che để phân biệt mất cân bằng nhãn với tổng loss nền dễ; Mask R-CNN theo hai người chồng nhau để tách bounding box, RoIAlign và mask riêng; DeepLabv3+ theo chân ngựa trước hàng rào để tách ngữ cảnh rộng, độ mịn của lưới và phục hồi biên. Ba bài qua kiểm dạy lại và cổng A/B.
- FACT: lint 0 lỗi; lần lượt 1/11/5 cảnh báo có lý do. Đã xem đủ 10/16/15 trang. Ba PDF giải thích bàn giao khớp bản build từng byte, ba PDF gốc không đổi. Nhóm 02 đã viết lại 9/11 bài, còn DETR và Segment Anything.

## 2026-12-01 — Viết lại DETR và Segment Anything, khép nhóm 02

- FACT: DETR theo ảnh mèo/chó để tách ghép một-một lúc học khỏi dự đoán không NMS; Segment Anything theo điểm trên lốp xe để phân biệt prompt mơ hồ, chọn mask và dùng lại image embedding. Sơ đồ SAM thể hiện lượt attention cuối và nhánh điểm IoU riêng. Cả hai qua kiểm dạy lại và cổng A/B.
- FACT: lint 0 lỗi, lần lượt 1/6 cảnh báo có lý do. Đã xem đủ 18/18 trang mỗi bài. Hai PDF giải thích bàn giao khớp bản build, hai PDF gốc không đổi. Đợt viết lại nhóm 02 đạt 11/11; backlog chưa xuất bản bắt đầu từ P3.7 Transformer-XL.

## 2026-12-01 — Viết lại Bahdanau Attention, Transformer và BERT

- FACT: P3.1 theo cụm “European Economic Area” để thấy bước sinh đổi chỗ đọc; P3.2 theo câu dịch mèo ăn cá để tách encoder self-attention, masked decoder self-attention và cross-attention; P3.3 theo cặp câu đi cửa hàng mua sữa để tách đoán token bị che, nhận biết câu liền sau và fine-tuning. Cả ba đạt kiểm dạy lại và cổng A/B.
- FACT: lint 0 lỗi, lần lượt 0/8/5 cảnh báo có lý do. Đã xem đủ 11/15/15 trang. Ba PDF giải thích bàn giao khớp bản build từng byte, ba PDF gốc không đổi.

## 2026-12-01 — Viết lại GPT-2, GPT-3 và T5

- FACT: GPT-2 theo một mẩu tin thư viện để tách tác động của cue khỏi cập nhật trọng số; GPT-3 theo ba prompt dịch `cheese` để phân biệt ví dụ trong ngữ cảnh với huấn luyện; T5 theo một câu bị che đoạn để nối sentinel, task prefix và chuyển giao, đồng thời tách thí nghiệm khảo sát khỏi công thức cuối. Cả ba đạt kiểm dạy lại và cổng A/B.
- FACT: lint 0 lỗi, mỗi bài 1 cảnh báo có lý do. Đã xem đủ 10/17/18 trang; ba PDF giải thích bàn giao khớp bản build từng byte, PDF gốc không đổi. Đã viết lại cả 6 bài đã bàn giao của nhóm 03.

## 2026-12-01 — Hoàn thành nhóm 03: Transformer-XL, XLNet, ELECTRA

- FACT: P3.7 giải thích cache và relative position qua hai đoạn câu; P3.8 lần theo thứ tự dự đoán và hai luồng qua “New York is a city”; P3.9 phân biệt từ được generator điền với token thực sự bị thay. Cổng A/B và kiểm dạy lại đều đạt; lint 0 lỗi/0 cảnh báo; đã xem đủ 10/9/9 trang.
- FACT: Errata LaTeXML cho ba nguồn; hỗ trợ giữ các mảnh bảng PDF liên trang trước một caption. Đã chạy converter trên ba nguồn và smoke kiểm cả hai engine. Bàn giao `5-Transformer-XL.pdf`, `6-XLNet.pdf`, `9-ELECTRA.pdf`; dời GPT-3 và T5 sang số 7 và 8 theo năm công bố, nội dung không đổi. Đã so từng byte cả chín cặp; tiếp theo P4.1 Adam.

## 2026-12-09 — Bàn giao Adam và Layer Normalization

- FACT: P4.1 theo hai chuỗi gradient để giải thích cỡ bước và bias correction, tách thí nghiệm khỏi bảo đảm hội tụ. P4.2 dùng hai mẫu để phân biệt trục Layer Normalization và Batch Normalization, rồi nối sang từng bước của RNN. Cả hai đạt cổng A/B và kiểm dạy lại.
- FACT: Lint 0 lỗi cho cả hai, 28/8 cảnh báo có lý do. Đã kiểm đủ 12/11 trang và so từng byte hai cặp PDF bàn giao với bản build/bản gốc. Bản trích xuất đã sửa riêng theo PDF nguồn; converter đã chạy trên cả hai và smoke kiểm cả hai engine.

## 2026-12-09 — Bàn giao AdamW và RoFormer

- FACT: P4.3 phân biệt khoản phạt L2 và phần co ngoài gradient qua hai trọng số; P4.4 dùng hai mũi tên để giải thích vì sao phép xoay cho điểm theo độ lệch vị trí có hướng. Cả hai đạt cổng A/B và kiểm dạy lại.
- FACT: Khôi phục thuật toán, cụm hình và tiêu đề bảng theo PDF nguồn. Converter chạy thành công cho hai paper; smoke HTML và PDF không đổi bản trích xuất đối chứng. Lint 0 lỗi, 23/9 cảnh báo có lý do; kiểm đủ 13/11 trang và so từng byte hai cặp PDF bàn giao.

## 2026-12-10 — Bàn giao GLU Variants Improve Transformer

- FACT: P4.5 dùng ví dụ hai danh sách (cổng và giá trị) để tách việc "qua hay không" khỏi "giá trị được đi tiếp" trong FFN, rồi nối sang năm công thức. Đạt cổng A/B và kiểm dạy lại.
- FACT: Đối chiếu 38 hàng bảng của `paper.md` với PDF bằng script và trang render; bốn hình tự vẽ (luồng dữ liệu, hàm cổng, log-perplexity, chênh lệch điểm fine-tuning). Lint 0 lỗi/0 cảnh báo; kiểm đủ 10 trang. Bản giải thích chép vào `final_result/` với số 4 trong nhóm 04 (nay là số 5 sau khi giao RMSNorm); RoFormer nay là số 6.

## 2026-12-10 — Bàn giao RMSNorm

- FACT: P4.6 dùng vector (1, 7, 1, 7) để tách phép dịch (trừ trung bình) khỏi phép co (chia cho RMS) của LayerNorm; chạy cùng ví dụ qua bất biến co giãn, gradient theo trọng số và pRMSNorm. Đạt cổng A/B và kiểm dạy lại.
- FACT: Cổng A tìm ra 3 lệch của HTML so với PDF (số bảng Transformer, số hình CIFAR-10, số 0 đệm trong bảng 10); đã thêm errata `rmsnorm` và tạo lại `paper.md`. Công thức gradient kiểm bằng số; hai mô phỏng và bốn hình tự vẽ cùng ba hình nguyên bản. Lint 0 lỗi/1 cảnh báo có lý do; kiểm đủ 12 trang. Bản giải thích chép vào `final_result/` với số 4 trong nhóm 04; GLU Variants đổi thành số 5 và RoFormer thành số 6.

## 2026-12-10 — Bàn giao Grouped-Query Attention (hoàn thành nhóm 4)

- FACT: P4.7 dùng bốn key $(1,0)$, $(3,2)$, $(0,4)$, $(2,2)$ để so ba cách chia bộ nhớ key value (mỗi head một bộ, hai nhóm, một bộ chung), rồi nối sang uptraining bằng lấy trung bình và việc chọn số nhóm. Đạt cổng A/B và kiểm dạy lại.
- FACT: Cổng A tìm ra HTML LaTeXML biến hình 3 đến 6 thành chữ rời (không có ảnh) và làm hỏng khối tác giả và footnote; đã thêm errata `html_pdf_figure_crops` và văn bản cho `grouped-query-attention`, tạo lại `paper.md`. Dữ liệu đồ thị lấy từ pgfplots trong `source.tar.gz`. Đọc thêm Shazeer (2019), Llama 2 và Mistral 7B để kiểm claim ngoài paper. Lint 0 lỗi/2 cảnh báo có lý do; kiểm đủ 10 trang. Bản giải thích chép vào `final_result/` với số 6 trong nhóm 04; RoFormer nay là số 7. Nhóm 4 hoàn thành 7/7.

## 2026-12-14 — Bàn giao ViT, Swin Transformer và MoCo (nhóm 5 đạt 3/12)

- FACT: Lô P5.1–P5.3 đạt cổng A/B và kiểm dạy lại; lint cả ba 0 lỗi (28/16/1 cảnh báo có lý do); PDF 15/13/13 trang đã xem đủ. `final_result/` nhóm 05 đánh số theo năm xuất bản: `1-MoCo.pdf` (CVPR 2020), `2-ViT.pdf` và `3-Swin Transformer.pdf` (đồng năm 2021, ViT trước theo thứ tự ID); cả ba cặp explain/original khớp SHA-256 với nguồn.
- FACT: ViT áp errata E1–E3 vào `scripts/paper_errata.json` và tạo lại `paper.md` (crop hình từ PDF đã cấu hình sẵn). Swin: errata E1–E6 mới ở mức đề xuất, các bảng được phiên âm từ PDF trong research. MoCo không cần errata chặn nội dung.
- FACT: Ba paper chạy song song bằng lane sub-agent `reviewer` trong ba folder kết quả riêng; lane `task` mặc định lỗi 401 không dùng được.

## 2026-12-14 — Áp errata Swin tại converter (đóng lệch cổng A P5.2)

- FACT: Errata E1–E6 của Swin đã vào `scripts/paper_errata.json` (khoá `swin-transformer`) và `paper.md` được tạo lại; header ghi đủ 9 chỗ sửa gồm Bảng 1 thành bảng Markdown, Bảng 7 chuyển sau Appendix A1, header Bảng 2(c)/3 gộp một hàng, số mũ kích thước khôi phục dạng $224^2$. Trước khi tạo lại, mô phỏng áp tuần tự 9 entry trên bản cũ khớp toàn bộ count.
- FACT: Cổng B và kiểm dạy lại giữ nguyên: bản publish không sửa (SHA-256 chốt cổng B khớp file hiện tại), cổng B đối chiếu trực tiếp với PDF; fingerprint `paper.md` mới và ghi chú tích hợp ở mục 1 của `swin-transformer.research.md`.

## 2026-12-14 — Mở rộng backlog thêm 20 paper và đánh số lại theo thứ tự năm (DEC-035)

- FACT: Thêm 20 paper vào `papers.md` và `plan.md` ở trạng thái `planned`: ALIGN, Flamingo, SigLIP, Florence-2 (Section 9); FCN (Section 2); ELMo (Section 3); DINOv2 (Section 5); StyleGAN, VQ-GAN, DALL-E (Section 6); PaLM (Section 7); PPO, Constitutional AI (Section 8); Generative Agents, Self-RAG (Section 10); DeepSeekMoE (Section 15); RWKV (Section 18); DataComp-LM (Section 19); Qwen-VL, Molmo (Section 20).
- FACT: Chèn theo thứ tự năm trong từng section và đánh số lại ID từ điểm chèn; entry trùng Mamba nay là P7.5 = P18.2. Section 2 còn 11/12 và Section 3 còn 9/10 (FCN, ELMo chưa làm); `final_result` nhóm 02 và 03 đã dời số tương ứng.
- FACT: `fetch_papers.py --arxiv-src` tải 20/20 bản gốc đạt (`siglip` chỉ có PDF); `--dry-run` exit 0: 154 unique papers (155 entries) — lệch 1 là entry trùng Mamba dùng chung một folder.

## 2026-12-14 — Hoàn thành SimCLR, BYOL, DINO (P5.4–P5.6)

- FACT: Ba paper đạt Definition of Done: cổng A/B và kiểm dạy lại `pass` cho cả ba (sau khi áp errata tại converter), lint 0 lỗi (48/12/58 cảnh báo có lý do), PDF 11/12/15 trang đã xem đủ, kiểm chứng toàn chuỗi độc lập (fingerprint, số văn xuôi đối chiếu PDF) không phát hiện sai lệch chưa phân loại.
- FACT: Errata đã áp vào `scripts/paper_errata.json` và tạo lại `paper.md`: SimCLR 3 entry (số hình phụ lục), BYOL 6 entry (rác HTML), DINO 46 entry sẵn có (tách entry #24 thành 4 entry ngắn; dedup phụ lục 2061→1292 dòng, crop 13 hình). Bài học P5.6: bước khôi phục số trích dẫn chạy trước errata nên `find` phải dùng số tham chiếu dạng PDF.
- FACT: `final_result/` nhóm 05 đánh số lại theo DEC-032: 1-MoCo, 2-SimCLR, 3-BYOL, 4-ViT, 5-Swin Transformer, 6-DINO (cả bản gốc và bản giải thích). Tổng bàn giao 47/154; nhóm 5 đạt 6/12, tiếp theo P5.7 VICReg.

## 2026-12-14 — Recheck P5.4–P5.6 (SimCLR, BYOL, DINO): số liệu + dễ hiểu

- FACT: Audit độc lập cả ba bản publish (mọi số đối chiếu research + paper gốc; đọc dễ hiểu lần dùng đầu theo `prompt.md` §3–5). Trị số headline đúng ở cả ba; phát hiện lỗi ngữ cảnh/thuật ngữ phải sửa trước khi coi là chuẩn.
- Sửa SimCLR: câu transfer §6 làm rõ tập augmentation của giai đoạn fine-tune chỉ cắt+lật (80,4/95,4 vs 78,4/94,2); bullet đầu ghi rõ cấu hình 4×/1000 epochs của 76,5 và 85,8; ghi τ=10 cho cấu hình không chuẩn hoá 57,2. Bổ gloss cosine similarity, ReLU, MLP, average pooling, ablation, gradient, eigenvalue/t-SNE.
- Sửa BYOL: §1 bỏ sai “positive đối chứng” thành bỏ negative pair (giữ cặp hai biến thể cùng ảnh); chú thích hình phân biệt baseline giám sát chuẩn paper trích với cột RandAugment tự huấn luyện; đoạn độ sâu ghi rõ ngoại lệ rms so với baseline đã công bố mở rộng; ghi chú paper in 94,8/94,9 lệch 0,1 theo hai bảng. Bổ gloss gradient, top-1, pooling, ReLU, histogram, mIoU/AP50/rms.
- Sửa DINO: ô Pred. hàng 6 Table 7 sang “có”; bỏ khẳng định thắng supervised “mọi mức khó” (Paris khó 34,4 < 37,2, thắng 3/4 mức); hiệu multi-crop suy ra đúng 1,8–4,8 điểm và BYOL+multi-crop tốt đầu huấn luyện rồi suy giảm; gắn lại bối cảnh bảy chế độ của Average Δ 5,6/2,4 (Table 10); sửa ngưỡng nhiệt độ giáo viên (tới 0,06 vẫn học được) và ký hiệu P×P. Bổ gloss feature, patch/token, MLP, ℓ2, SGD, CE/MSE/INCE, GeM, whitening.
- FACT: Cổng B recheck pass cho mệnh đề bị chạm, ghi trong research từng paper kèm SHA-256 mới; lint 0 lỗi cả ba (SimCLR 53 warn, BYOL 20 warn, DINO 67 warn, có lý do trong lint-report); build lại PDF (SimCLR 11 trang, BYOL 12 trang, DINO 15 trang), kiểm tra text layer và render trang, chép vào `final_result/paper_explain/05-vit-self-supervised-vision/` (2-SimCLR, 3-BYOL, 6-DINO).
- FACT: `plan.md` bảng Phase sửa Section 5 từ 3/12 thành 6/12 cho khớp tracker (số cũ đã stale).

## 2026-12-14 — Hoàn thành VICReg, Barlow Twins, MAE (P5.7–P5.9)

- FACT: Ba paper đạt Definition of Done theo workflow đầy đủ (cổng A đối chiếu toàn bộ `paper.md` + hình với `paper.pdf`, Research có sổ số liệu và claim registry đã verified, Editorial một lượt, kiểm dạy lại, cổng B từng mệnh đề): lint 0 lỗi (VICReg 1 warn, Barlow Twins 22 warn, MAE 25 warn, đều có lý do chấp nhận), PDF 12/13/14 trang đã build và xem contact-sheet toàn bộ, không trang trắng, bảng/hình nguyên vẹn.
- FACT: Errata đã áp vào `scripts/paper_errata.json` và tái tạo `paper.md`: VICReg E1–E3 (bảng rỗng sau Abstract, khối Algorithm 1 bị lặp hai lần, tham chiếu “Appendix ??” chưa giải quyết giữ nguyên dấu vết), Barlow Twins D1 (nhãn footnote thừa “affiliationnotice:”), MAE E-A1, E-A2a–l (12 tham chiếu bảng mất số panel), E-A3 (bảng baseline ViT-L lệch hàng đầu rỗng). Header cả ba `paper.md` không còn cảnh báo errata không khớp; SHA-256 mới ghi trong research từng paper. Lưu ý: find của errata phải neo trên bản md tiền-assemble vì converter gộp các dòng trống liên tiếp khi xuất file.
- FACT: Paper tự không nhất quán đã ghi trong research, không “sửa” ý nguồn: VICReg in “60,4” bằng dấu phẩy ở Bảng 3, header Bảng 12 là 16834 mâu thuẫn văn bản 16384, `scale=(0.08, 0.1)` mâu thuẫn dải crop 0.08–1.0 trong câu văn; publish dùng dải crop của câu văn và tránh số chiều cột cuối của Bảng 12.
- FACT: `final_result/` nhóm 05 thêm 7-Barlow Twins (ICML 2021), 8-VICReg (ICLR 2022), 9-MAE (CVPR 2022) theo DEC-032 — năm kỷ yếu chính thức, hoà năm giữ thứ tự ID trong `plan.md`; cả bản gốc và bản giải thích, SHA-256 khớp bản trong `papers/`/`results/`. Tổng bàn giao 50/154; nhóm 5 đạt 9/12, tiếp theo P5.10 BEiT.
