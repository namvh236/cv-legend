# Decisions — Decision log

> Chỉ ghi quyết định thực sự. Hypothesis → `questions.md`.

## DEC-001 — `prompt.md` là tiêu chuẩn nội dung của mọi guide

Date: 2026-10-06
Decision: Mỗi guide theo đúng vai trò, quy tắc và cấu trúc output của `prompt.md` (cấu trúc mục 0–13 đã được thay bằng mục 0–9 + Phụ lục ở DEC-015).
Reason: Người dùng yêu cầu dùng `prompt.md` làm tiêu chuẩn.
Evidence: Yêu cầu người dùng 2026-10-06; `prompt.md`.
Impact: Khung file trong `guide.md` §4; QA trong `guide.md` §5.

## DEC-002 — Xử lý papers theo thứ tự `papers.md`

Date: 2026-10-06
Decision: Section 1 → 20, trong section theo số thứ tự; mỗi lần 1 paper `in_progress`.
Reason: Không có thứ tự ưu tiên nào khác được cung cấp; `papers.md` đã sắp theo chủ đề và mốc thời gian.
Evidence: Heading `papers.md` có khoảng năm (vd "CNN & Deep Learning — 1998 → 2017").
Impact: Paper đầu tiên là P1.1; tracker trong `plan.md`.

## DEC-003 — Output ở `cv-legend/results/<slug>.md`, slug gán trước

Date: 2026-10-06
Decision: Một file / paper; slug gán sẵn trong `plan.md`, quy tắc sinh slug ở `guide.md` §3.
Reason: Người dùng yêu cầu `results/<paper-name>.md`; slug cố định tránh trùng/lệch tên giữa các agent.
Evidence: Yêu cầu người dùng 2026-10-06.
Impact: Agent không tự đặt tên khác; entry mới phải theo quy tắc slug. Đường dẫn output đổi thành folder `results/<slug>/guide.md` theo DEC-013.

## DEC-004 — Agent tự lấy nguồn từ URL trong `papers.md`

Date: 2026-10-06
Decision: `prompt.md` viết "Mình đính kèm file PDF"; trong loop này agent tải PDF từ URL của entry tương ứng trong `papers.md`.
Reason: Không có PDF đính kèm trong thư mục; `papers.md` cung cấp link cho mọi entry.
Evidence: `papers.md`; thư mục không chứa PDF.
Impact: Bước 2–3 của `guide.md` §2 (tải + xác minh nguồn khớp title).

## DEC-005 — Entry trùng dùng chung một guide

Date: 2026-10-06
Decision: P7.4 và P18.1 (Mamba, cùng URL 2312.00752) → một file `mamba.md`; khi hoàn thành, cả hai entry đều `completed`.
Reason: Tránh làm trùng việc và tạo hai file cho cùng một paper.
Evidence: `papers.md` Section 7 mục 4 và Section 18 mục 1 cùng title + URL.
Impact: Tổng số guide duy nhất = 134 (135 entry). Theo DEC-013: folder chung `papers/mamba/`, `results/mamba/`.

## DEC-006 — `guide.md` là runbook vận hành của agent

Date: 2026-10-06
Decision: `guide.md` (trước đó rỗng, chưa có vai trò) chứa quy trình xử lý 1 paper, naming, Definition of Done, giao thức cập nhật state.
Reason: Tách "cách làm việc" khỏi state files và khỏi `prompt.md` (read-only).
Evidence: `guide.md` rỗng lúc bootstrap; không có mô tả vai trò trong `bootstrap.md`.
Impact: Agent đọc `guide.md` trước khi xử lý paper.

## DEC-007 — Definition of Done cho một paper

Date: 2026-10-06
Decision: `completed` chỉ khi file guide tồn tại và qua toàn bộ checklist `guide.md` §5 (bao gồm: nguồn đã đọc thực sự, đủ mục, có nhãn nguồn).
Reason: Người dùng yêu cầu không đánh dấu hoàn thành khi chưa thực sự hoàn thành.
Evidence: Yêu cầu người dùng 2026-10-06; `prompt.md` quy tắc 2–3.
Impact: `plan.md` status, `results.md` index.

## DEC-008 — `papers.md` và `prompt.md` là read-only

Date: 2026-10-06
Decision: Không sửa hai file này; status từng paper lưu ở `plan.md`; lỗi/contradiction phát hiện trong chúng ghi ở `questions.md`.
Reason: Người dùng chỉ định đây là hai file quan trọng không được cập nhật.
Evidence: Yêu cầu người dùng 2026-10-06; `bootstrap.md` §2.
Impact: Cột status/ghi chú chỉ tồn tại trong `plan.md`.

## DEC-009 — Tooling đọc PDF: PyMuPDF qua `uv` + `scripts/paper_pdf.py`

Date: 2026-10-06
Decision: Tải và extract text bằng `scripts/paper_pdf.py` (PyMuPDF, chạy qua `uv run --with pymupdf`); render trang sang PNG để đọc figure/công thức. Cache ở `/tmp/papers/<ID>/`.
Reason: Môi trường không có `pdftotext`/`pypdf`; `uv` có sẵn. Khi xử lý P1.1, text extract mất ký hiệu toán → cần render trang.
Evidence: P1.1 — 47 trang extract thành công; công thức (5)–(9), (17)–(21) chỉ đọc được qua ảnh render.
Impact: `guide.md` §8; đóng Q-009. Lệnh `extract` đã được thay bằng `paper.md` (DEC-012); `render` giữ nguyên.

## DEC-010 — Tải sẵn toàn bộ papers vào `cv-legend/papers/<slug>/`

Date: 2026-10-06
Decision: `scripts/fetch_papers.py` (stdlib) đọc `papers.md` (URL) + `plan.md` (slug), tải một lần mọi paper vào `papers/<slug>/paper.pdf|html`, tuỳ chọn arXiv LaTeX source (`source.tar.gz`), ghi `papers/manifest.json`. Người dùng chạy script. Thay cho bước tải từng paper vào `/tmp` (DEC-004 vẫn đúng về nguồn: URL trong `papers.md`).
Reason: Người dùng yêu cầu (2026-10-06): tải hết trước, sau đó chuyển PDF → `.md` từng paper.
Evidence: Chạy thử trên bản sao tạm: P1.1 (PDF ngoài arXiv), P7.4/P18.1 (arXiv + source, dùng chung folder `mamba`), P12.2 (HTML) — 3/3 ok; chạy lại → skip file đã có.
Impact: `guide.md` §2 bước 2, §8. Bước PDF → `.md` chờ người dùng chốt định dạng (Q-012).

## DEC-011 — Sửa 3 link sai trong `papers.md`; tạm dừng P20.1

Date: 2026-10-06
Decision: Thay link P1.2 → NeurIPS 2012 PDF, P1.7 → JMLR 2014 PDF, P3.7 → arXiv `1901.02860` trong `papers.md` và `plan.md`. P20.1 giữ link cũ, status `blocked`; `fetch_papers.py` bỏ qua entry `blocked` (trừ khi gọi `--only`).
Reason: Người dùng cho phép sửa link (ngoại lệ có chủ đích với DEC-008) và yêu cầu tạm dừng P20.1, ưu tiên xử lý PDF.
Evidence: Q-002, Q-003, Q-013 (arXiv API + tải thử: trang 1 của 3 PDF mới đúng title/tác giả); Q-014.
Impact: Chỉ đúng 3 dòng URL trong `papers.md` thay đổi; tiêu đề/thứ tự giữ nguyên. Tổng mục tiêu tải: 133 paper duy nhất.

## DEC-012 — Chuyển mỗi paper sang `papers/<slug>/paper.md` bằng `scripts/paper_to_md.py`

Date: 2026-10-06
Decision: Một `paper.md` + `figures/` cho mỗi paper, sinh tự động (không sửa tay). Engine `auto`: paper arXiv → LaTeXML HTML (`arxiv.org/html/<id>`, fallback `ar5iv`), giữ công thức dạng LaTeX và tải hình; `paper.html` → cùng converter; còn lại hoặc khi arXiv không có HTML → pymupdf4llm trên `paper.pdf` (marker trang, ảnh vụn công thức → marker "xem trang N"). Header `paper.md` ghi engine + cảnh báo; mục lục có số dòng. `paper_pdf.py` chỉ còn lệnh `render` (lệnh `extract` bị thay bằng `paper.md`). Script khai báo dependency inline, chạy bằng `uv run scripts/<file>.py`.
Reason: Người dùng yêu cầu chuyển PDF → `.md` lưu theo tên paper (Q-012). Text extract thô làm mất ký hiệu toán (bài học P1.1); HTML LaTeXML của arXiv giữ được công thức. Không có pandoc; marker/nougat quá nặng.
Evidence: P1.1 (pdf engine, 47 trang): 41 hình, mục lục khớp số dòng, ký hiệu toán trong text bị mất như dự kiến → marker trang. P1.5 ResNet (html): công thức (1)(2) dạng LaTeX, 7 hình SVG, bảng Markdown. P12.2 (paper.html): ok.
Impact: `guide.md` §2 bước 2, 4, §8; `fetch_papers.py` không retry lỗi HTTP 4xx (trừ 429).

## DEC-013 — Cấu trúc folder theo paper cho cả nguồn và sản phẩm

Date: 2026-10-06
Decision: `papers/<slug>/` = `paper.pdf`|`paper.html` + `paper.md` + `figures/`; `results/<slug>/` = `guide.md` + `figures/` (hình được nhúng trong guide, copy từ `papers/<slug>/figures/`). Guide P1.1 chuyển từ `results/<slug>.md` sang `results/<slug>/guide.md`, thêm hình Fig 2 vào mục 0.
Reason: Yêu cầu người dùng 2026-10-06: mỗi paper một folder, có folder con `figures/`, ở cả `papers/` và `results/`.
Evidence: Yêu cầu người dùng; P1.1 đã theo layout mới.
Impact: Thay đường dẫn output của DEC-003; `guide.md` §3–§5; README, AGENTS.md, overview, plan, results, working.

## DEC-014 — `paper.md` bỏ References; figure PDF cắt theo caption; khoá version thư viện

Date: 2026-10-06
Decision:
- `paper.md` cắt danh sách References (giữ trích dẫn `[n]` trong bài).
- Engine pdf không lưu từng ảnh nhúng nữa mà cắt vùng trang của mỗi figure/table theo caption "Fig./Table N" → `fig-NN.png`/`table-NN.png`; bỏ ảnh nhỏ không caption; engine html đặt tên hình theo caption (`fig-NN.svg`).
- Thư viện khoá version trong `pyproject.toml` (pin chính xác) + `uv.lock` (toàn bộ dependency bắc cầu); bỏ inline metadata trong script.
Reason: Người dùng phản hồi 2026-10-06: `paper.md` không cần References; `figures/` toàn ảnh rác (P1.1 có 41 ảnh gồm dấu ngoặc của công thức, nhãn "(a)", ảnh chân dung tác giả, figure bị tách mảnh); yêu cầu file `.toml` khoá version.
Evidence: P1.1 sau sửa: 34 figure `fig-01…fig-34` + `table-01`, đúng số lượng Fig. 1–34 của paper, 2 ảnh chân dung bị bỏ. ResNet (html) 7 hình `fig-01…07`; Mamba (html) 16 hình theo caption; ResNet `--engine pdf`: 7 figure, kể cả Fig 2 có caption nằm trong vùng ảnh.
Impact: `guide.md` §8, README, AGENTS.md. Thay phần đặt tên hình của DEC-012.

## DEC-015 — Viết lại `prompt.md` cho người mới; xoá guide cũ để sinh lại

Date: 2026-10-09
Decision:
- Đối tượng đọc = người chưa biết AI/CV/LLM. `prompt.md` viết lại: nguyên tắc vàng (nói đơn giản → so sánh đời thường → ví dụ cụ thể chạy qua cơ chế; 1 ví dụ xuyên suốt; thuật ngữ giải thích tại chỗ; hạn chế công thức/số liệu; nhãn `[Ví dụ]` cho số tự đặt; "test người mới" trước khi nộp) và cấu trúc mới mục 0–9 + Phụ lục (gộp Training ngắn lại, gộp Đọc phản biện + Limitations, bỏ bảng "cải tiến" và Contribution riêng; glossary chuyển thành từ điển cho người mới).
- Xoá `results/alexnet/` và `results/gradient-based-learning-applied-to-document-recognition/`. P1.1, P1.2 về `planned`; xoá insight/index trong `results.md` vì nguồn là guide đã xoá. `papers/` (nguồn, `paper.md`, `figures/`) giữ nguyên.
- Cập nhật `guide.md` §4–§5 (khung + DoD).
Reason: Người dùng phản hồi 2026-10-09: workflow chạy ổn nhưng guide giải thích quá phức tạp, người ít kiến thức AI/CV/LLM đọc không hiểu; cần đơn giản, thân thiện, có ví dụ minh hoạ cực kỳ dễ hiểu. Người dùng yêu cầu xoá kết quả cũ và sửa prompt.
Evidence: Yêu cầu người dùng 2026-10-09.
Impact: Ngoại lệ thứ hai với DEC-008 (cho phép sửa `prompt.md`; `papers.md` vẫn read-only). Cập nhật `overview.md`, `plan.md`, `working.md`, `results.md`, `questions.md` (Q-010, Q-011), README, AGENTS.md.

## DEC-016 — Đặt tên file guide là `results/<slug>/<slug>.md`; quy ước định dạng PDF-friendly

Date: 2026-10-15
Decision:
- File guide đổi từ `results/<slug>/guide.md` sang `results/<slug>/<slug>.md` (vd `results/alexnet/alexnet.md`). Folder `figures/` giữ nguyên.
- Thêm quy ước định dạng vào `guide.md` §4 và một mục checklist ở §5: code block không lồng trong danh sách, dòng code ≤ ~78 ký tự, mỗi hình có chú thích hiển thị bên dưới.
Reason: Người dùng yêu cầu đặt tên theo tên paper; tên `guide.md` còn trùng với runbook `research-guide-loop/guide.md`. Người dùng dự định convert guide sang PDF để in.
Evidence: Thử convert `alexnet.md` → HTML (Python-Markdown) → PDF (`pymupdf.Story`, 15 trang A4): tiếng Việt, bảng, hình hiển thị đúng; lỗi tìm thấy: code block thụt 2 khoảng trắng trong danh sách bị gộp thành 1 dòng, sơ đồ 84–137 ký tự bị xuống dòng, chú thích hình biến mất (alt text không in). Đã sửa trong guide AlexNet và kiểm lại trên PDF.
Impact: Thay đường dẫn output của DEC-013. Cập nhật `guide.md` §2–§5, `plan.md`, `overview.md`, `working.md`, README, AGENTS.md. Chưa có script convert PDF trong repo (chưa được yêu cầu).

## DEC-017 — Thử nghiệm guide 2 file (người mới + đào sâu); chưa sửa `prompt.md`

Date: 2026-10-15
Decision (tạm thời, đang thử trên P1.2 AlexNet):
- Mỗi paper thử có 2 file: `results/<slug>/<slug>.md` (người mới) và `results/<slug>/<slug>-deep.md` (chi tiết kỹ thuật, ablation đầy đủ, số liệu không nhất quán, ghi chú kiểm toán nguồn). Nội dung pipeline (ID, `paper.md`, số trang render, tên paper kế tiếp trong repo) chỉ nằm ở file deep.
- Thẻ nguồn giữ trong `.md` nhưng gắn theo đoạn/gạch đầu dòng; bước build PDF (chưa viết) sẽ đổi `[Paper: …]` thành chú thích; `[Suy luận]`/`[Ngoài paper]` hiện inline; bỏ thẻ `[Ví dụ]`, thay bằng chữ "Ví dụ (tự đặt)".
- Phần tự kiểm tra có gợi ý trỏ về mục liên quan, không kèm đáp án.
- Thứ tự: viết lại AlexNet → thử 1 paper khác loại → rồi mới chốt và sửa `prompt.md` (cần người dùng duyệt).
Reason: Hai người review độc lập (2026-10-15) đánh giá guide AlexNet bản 1 chính xác nhưng chưa dễ với người mới, nhiều thuật ngữ, lặp ý, lẫn ghi chú pipeline. Người dùng chọn các phương án trên.
Evidence: Review 1 (12 điểm) và review 2 (8/10). Đã kiểm chứng trên file: ví dụ pooling cũ cho cùng kết quả (5, 8) ở cả hai cách; glossary thiếu nơ-ron/kênh/tanh/epoch; ReLU 17 lần, dropout 15 lần; 110 thẻ nguồn trong ~6.700 từ. Sau sửa: `alexnet.md` ~5.000 từ, in 10 trang A4 (bản cũ 15 trang); `alexnet-deep.md` 7 trang.
Update 2026-10-15 (người dùng): không đặt mục tiêu độ dài; "càng dài, chi tiết, bóc tách đầy đủ càng tốt". Giữ 10 trang cho bản người mới, không cắt nội dung; chi tiết thêm đặt ở file deep.
Impact: `guide.md` §3–§4 (ghi chú thử nghiệm), DoD §5 chưa đổi. README, AGENTS.md, overview chưa cập nhật cho file `-deep` cho tới khi chốt template.

Update 2026-10-15 (thử ResNet, theo thứ tự đã chốt): ResNet (paper về tối ưu hoá/kiến trúc, nguồn arXiv HTML, 12 trang + phụ lục nhận dạng vật thể) viết được đúng cấu trúc 2 file: `resnet.md` ~7.900 từ (in 16 trang), `resnet-deep.md` ~6.300 từ (13 trang). Phát hiện cần ghi vào template khi chốt: (1) khái niệm nền khác nhau theo paper, ví dụ cần giải thích "lỗi huấn luyện vs lỗi test" mới hiểu được degradation; (2) thí nghiệm đối chứng (plain vs residual) cần được giải thích là "nhóm đối chứng"; (3) engine html của `paper_to_md.py` làm sai số bảng trong các tham chiếu (ví dụ "Table 5" thay vì "Table 4", "Table 8 and 8"); phải đối chiếu số bảng theo chú thích và PDF; (4) hình SVG phải đổi sang PNG; hình rất cao (Fig 3 của ResNet) bị thu nhỏ khi in; (5) kiểm chứng số liệu bằng cách tự tính lại FLOPs/tham số từ bảng kiến trúc khớp paper, nên ghi vào quy trình QA.

Update 2026-10-30 (review ngoài lần 2 trên AlexNet, người dùng chọn từng phương án): (1) `alexnet.md` cắt còn ~3.860 từ / 23 KB (trước ~5.000 từ / 30 KB, giảm ~23%, chưa đạt mức 30–40% đề xuất vì cắt thêm sẽ bỏ phép so sánh/ví dụ mà `prompt.md` bắt buộc); bỏ bảng kích thước 10 bước (giữ sơ đồ + giải thích 224 → 55), rút mục 6–7, bỏ hình Fig 1 khỏi bản người mới. Điều này thay "Update 2026-10-15 (người dùng): không đặt mục tiêu độ dài". (2) `alexnet-deep.md` viết lại thành bài phân tích đọc độc lập cho người có nền ML/DL (TL;DR, đóng góp, bảng kiến trúc có MAC, phân tích hậu kiểm gắn `[Ngoài paper]`/`[Suy luận]`); định nghĩa deep đổi từ "những gì người mới chưa cần" thành "những gì người có nền DL cần mà paper không nói". (3) Thêm file `<slug>.audit.md` cho phạm vi đọc, công thức đối chiếu, số tự tính, nguồn ngoài đã dùng, chỗ không nhất quán của paper, việc còn mở. (4) Hình dùng số gốc của paper (`Fig N của paper`), hình tự vẽ ghi "Hình tự vẽ". (5) Giữ thẻ `[Paper: …]` trong `.md`, để bước build PDF xử lý. Sửa lỗi nội dung: nhãn cơ chế bão hoà tanh, footnote 3 (mạng CIFAR-10, không phải AlexNet), dropout "xác suất 0,5", thêm trừ mean activity, thêm giải thích padding cho 224 → 55, ghi ref [10] có cả ba tác giả AlexNet.
Chưa quyết (chờ người dùng): ràng buộc "beginner ngắn hơn deep" hiện chưa đạt (beginner 23 KB, deep 20 KB); ghi vào `prompt.md`/checklist khi chốt template. ResNet (2 file, chưa theo layout mới) chưa động tới.

## DEC-018 — Paper Analysis Publishing Standard: tách Research và Editorial, linter, renderer

Date: 2026-10-30
Decision:
- Pipeline hai giai đoạn độc lập. **Research** viết `<slug>.research.md` (số liệu kèm vị trí, số tự tính, suy luận, bảng "Đăng ký claim ngoài paper" với trạng thái `verified`/`unverified`; không bao giờ build PDF). **Cổng kiểm chứng**: claim ngoài paper phải đọc nguồn gốc, không kiểm chứng được thì bị chặn khỏi bản publish. **Editorial** viết `<slug>-overview.md` và `<slug>-deep.md` bằng hai lần gọi riêng, theo template cố định, không nhãn nguồn, không chú thích số, không ghi chú pipeline.
- `prompt.md` viết lại hoàn toàn thành Publishing Standard (đối tượng, template H2, văn phong dán nguyên khối cho editor, few-shot, tóm tắt luật linter và renderer). Thay prompt "người mới" của DEC-015: bỏ ví von dày đặc, ví dụ tính từng ô, ví dụ xuyên suốt, từ điển dài, tự kiểm tra, "Đọc tiếp"; Overview tối đa 2 phép ví von, Deep Dive không ví von.
- Thêm `scripts/lint_guide.py` (L-01…L-20: nhãn nguồn, chú thích số, cụm từ cấm, đại từ, thuật ngữ tự chế, ngoặc lồng, bảo toàn số so với research file, claim unverified, template, link `.md`, URL thô; cảnh báo độ dài câu, ví von, ngân sách từ, lặp ý, bullet dài, ô bảng dài) và `scripts/build_pdf.py` (A4, Noto Serif/Sans trong `scripts/fonts/`, bảng/hình không bị cắt qua trang, header/footer, outline, link). Thêm `markdown==3.8.2` vào `pyproject.toml` và `uv.lock` (3.11.x yêu cầu Python ≥ 3.11, không hợp `requires-python >= 3.10`).
- Layout `results/<slug>/` mới: `<slug>.research.md`, `-overview.md`, `-deep.md`, hai PDF, `lint-report.md`, `figures/`. Thay layout 3 file thử nghiệm của DEC-017 (bỏ `<slug>.audit.md`: nội dung nằm trong research file). Quy ước hình DEC-017 giữ nguyên.
- Sửa nội dung AlexNet làm bài nghiệm thu (A-01…A-12): bỏ phân tích `fan_in·σ²` (không suy ra được kết luận), sửa tiêu đề cột và thứ tự max-pool trong bảng kiến trúc, chuyển 224/227 vào ghi chú tái lập của Deep Dive, thay ví dụ tích chập 4×4 bằng hình filter trượt, bỏ mạch ví dụ con báo, bỏ tự kiểm tra và "Đọc tiếp", nêu bối cảnh ensemble cạnh con số 15,3%.
Reason: Người dùng gửi prompt refactor 2026-10-30 sau khi thấy bản AlexNet đúng nội dung nhưng thất bại về biên tập: lớp kiểm chứng phủ lên văn bản, ghi chú pipeline lọt vào bài, giọng giảng bài, lặp ý, lỗi render. Prompt đó cũng là sự cho phép rõ ràng sửa `prompt.md` (ngoại lệ thứ ba với DEC-008; `papers.md` vẫn read-only).
Evidence: Cổng kiểm chứng AlexNet đọc toàn văn 12 nguồn (VGG, ZFNet, ResNeXt, NiN, GoogLeNet, ResNet, Glorot, He, Batch Normalization, Dropout, One weird trick, hai bài Cireşan) và mã nguồn torchvision: 17 claim verified, 3 claim unverified bị chặn (xem research file mục 5). Phát hiện mới: Sec 3.2 của AlexNet dẫn tham chiếu số 5 cho CNN dạng cột nhưng kiến trúc nhiều cột nằm ở tham chiếu số 4; bài One weird trick ghi conv4 có 384 filter, khác torchvision (256). Linter chạy 3 vòng, vòng cuối 0 error và 0 warn trên hai bản publish; self-test với file cố ý sai bắt được L-01…L-10, L-18. PDF: overview 5 trang, deep 7 trang.
Impact: `guide.md` viết lại §2–§5, §8; `prompt.md` thay mới; `AGENTS.md`, `README.md` cập nhật. ResNet (layout cũ) cần làm lại theo pipeline mới, chờ người dùng duyệt. Q-011 (so sánh LeNet-5 → AlexNet) vẫn mở vì guide P1.1 chưa có.

## DEC-019 — Cân lại Overview và Deep Dive (patch 02): lý giải thay cho nhiều số

Date: 2026-11-02
Decision:
- Overview không chứa bằng chứng chi tiết: tối đa 2 số ablation cho cả bài, bỏ kết nối giữa các GPU, huấn luyện tối đa 1 câu, kết quả 2012 viết trong 2–3 câu thay bảng, cảnh báo thống kê chuyển sang Deep Dive. Ngân sách 1.300–1.800 từ.
- Deep Dive viết mỗi kỹ thuật cốt lõi theo bốn bước (cấu hình, cơ chế, bằng chứng, đánh giá), tổng hợp chéo giữa các mục, không lặp Overview, ngân sách 2.400–3.200 từ, ít nhất 2 hình (biểu đồ % tham số so với % MAC, sơ đồ chia GPU, Fig 3 của paper), công thức LaTeX. Bỏ mục Tài liệu tham khảo và câu giới thiệu đối tượng; công trình ngoài paper nêu trong câu dạng `Tên (Tác giả, năm)`.
- Cổng kiểm chứng thay bằng phân loại tri thức: `textbook` (không cần verify, cả hai bản), `external-claim` (phải `verified`, tối đa 1 con số mỗi công trình, chỉ Deep Dive), `hypothesis` (hợp lý, không mâu thuẫn số liệu, luôn có cụm rào đón, chỉ Deep Dive). Luật editor đổi từ "không thêm thông tin mới" thành "chỉ dùng thông tin có trong research file, được diễn giải cơ chế `textbook` và `hypothesis` đã có ở đó". Research stage chịu trách nhiệm sinh cơ chế.
- Linter: thêm L-18 (câu giới thiệu đối tượng), L-19 (≥ 2 hình ở Deep Dive), L-20 (công thức trong code block), L-21 (Overview ≤ 2 số ablation), L-22 đến L-25 (warn: không giải thích cơ chế, trùng Overview, "Thứ nhất … Thứ ba", nhiều số cho một công trình); L-09 báo lỗi khi có mục Tài liệu tham khảo; ngưỡng riêng cho Deep Dive. Ba luật phụ cũ (URL thô, ô bảng dài, nhãn research) đổi số thành L-26, L-27, L-28 vì patch dùng L-18 đến L-20 cho luật mới.
- Renderer: công thức dựng bằng matplotlib mathtext (STIX) thành PNG thay cho KaTeX/MathJax (không cần trình duyệt hay Node); bảng không vừa chỗ tách theo hàng và lặp header thay vì chuyển nguyên sang trang sau; thêm `matplotlib==3.10.8` vào `pyproject.toml` và `uv.lock`.
Reason: Người dùng gửi patch 02 sau khi thấy bản AlexNet đã sạch văn nhưng Overview chi tiết và dễ hiểu hơn Deep Dive (Overview chiếm nội dung Deep Dive, Deep Dive mất lớp lý giải, kiểm chứng áp sai đối tượng, thiếu tổng hợp và hình).
Evidence: AlexNet chạy lại: Overview 1.642 từ / 5 trang / 3 hình; Deep Dive 3.188 từ / 8 trang / 3 hình và 3 công thức hiển thị; linter 0 error, 0 warn; tỉ lệ trigram của Deep Dive xuất hiện trong Overview 5,6% (trước patch chưa đo); `lint_guide.py` self-test bắt L-07, L-09, L-18, L-19, L-20, L-21, L-22, L-24, L-25 và L-23 trên cặp file trùng nhau.
Impact: `prompt.md` viết lại; `guide.md` §2, §4, §5, §8; README, AGENTS; `scripts/lint_guide.py`, `scripts/build_pdf.py`; `results/alexnet/` (research file mục 6, hai bản publish, hình `params-vs-mac.png` và `two-gpu.png` mới, Fig 3 khôi phục, hai PDF). ResNet vẫn ở layout cũ, làm sau theo yêu cầu người dùng.

## DEC-020 — Sửa AlexNet theo review và chạy thử chuẩn trên paper thứ hai (Attention Is All You Need)

Date: 2026-11-02
Decision:
- Sửa AlexNet theo 9 điểm review: câu Fig 3 phản bác sai (paper có nêu nguyên nhân ở Sec 3.5 và Sec 6.1, chỉ không giải thích vì sao phân công theo màu), mâu thuẫn giữa bullet đầu bài và mục 6, "Paper không phải CNN đầu tiên" thành "AlexNet không phải CNN đầu tiên", lặp chữ, dấu thập phân trong công thức (`0{,}75`), mục 7 bỏ đoạn mở liệt kê trùng bảng và câu "Bài học thiết kế", bỏ giả thuyết weight decay (yếu với ReLU), dãn dòng ở công thức inline, mục Thuật ngữ nằm một mình ở trang cuối.
- Renderer: lề dọc ảnh công thức inline giảm (0,8 pt thay cho 3 pt) để không dãn dòng; hình cao bị giới hạn 330 pt; khi hình không vừa chỗ, các đoạn văn liền sau lấp chỗ trống trước; heading cần 100 pt (trước 110 pt) phía dưới.
- Chạy thử trọn pipeline trên P3.2 để kiểm tra tính tổng quát: tải, chuyển, research file (mục 1 đến 6), 6 công trình ngoài paper `verified` (cộng một dòng năm công bố) và 3 claim `unverified` bị chặn, hai bản publish, lint, PDF. Kết quả chưa tính `completed`: người dùng chưa duyệt.
- Sửa các chỗ template và linter chỉ đúng với AlexNet, phát hiện khi chạy trên paper thứ hai: (1) L-25 dùng danh sách công trình cố định của AlexNet nên im lặng bỏ sót ở paper khác; nay lấy tên công trình từ bảng đăng ký claim; (2) L-21 và L-25 chỉ đếm `%` và "lần", nay thêm BLEU, F1, điểm, PPL, mAP, AP, FID, accuracy; (3) L-07 hiểu `{,}`; (4) `prompt.md` §4.2 mục 2 và bảng hình không còn ép bảng kernel/stride/MAC, biểu đồ tham số so với MAC hay sơ đồ chia GPU: chọn loại hình phù hợp với paper, tối thiểu 2 hình ở Deep Dive.
Reason: Review ghi nhận bản AlexNet đã tách vai hai tài liệu nhưng còn lỗi nội dung và render; luật được tinh chỉnh trên một paper nên nguy cơ "overfit" AlexNet.
Evidence: AlexNet: Overview 1.565 từ / 4 trang / 3 hình; Deep Dive 3.181 từ / 7 trang / 3 hình; lint 0 error, 0 warn. Transformer: Overview 1.382 từ / 4 trang / 2 hình; Deep Dive 3.146 từ / 7 trang / 3 hình tự vẽ và 5 công thức hiển thị; lint 0 error, 0 warn, tỉ lệ trigram Deep Dive trong Overview 5,5%. Linter lần đầu trên Transformer bắt L-04, L-06, L-11, L-13, L-24, L-27 thật; không có luật nào báo sai trên cả hai paper, nhưng L-25 và L-21 im lặng bỏ sót trước khi sửa.
Impact: `scripts/lint_guide.py`, `scripts/build_pdf.py`, `prompt.md`; `results/alexnet/` (hai bản publish, research file mục 6.3, lint-report, hai PDF); `results/attention-is-all-you-need/` mới; `papers/attention-is-all-you-need/` mới (tải và chuyển). ResNet vẫn ở layout cũ.

## DEC-021 — Mỗi paper một tài liệu: gộp Overview và Deep Dive

Date: 2026-11-02
Decision:
- Output của mỗi paper chỉ còn một tài liệu `results/<slug>/<slug>.md` (và `<slug>.pdf`). Overview và Deep Dive vẫn được viết như hai bản nháp độc lập theo `prompt.md` §3–§6 (giữ nguyên chất lượng từng lớp), đặt trong `results/<slug>/_sources/`, không build PDF, rồi gộp theo `prompt.md` §9.
- Quy tắc gộp: deep là khung, đoạn overview đứng đầu mỗi mục, dùng nguyên câu chữ (chỉ sửa câu nối, xoá câu trùng, đổi số mục trong tham chiếu), không thêm fact, hai bản cùng một fact thì giữ một lần, câu rào và nhãn "phân tích ngoài nội dung paper" phải đứng cạnh đúng claim. Skeleton gộp: Bài toán và bối cảnh · Kiến thức nền · Kiến trúc · Các kỹ thuật cốt lõi (tiểu mục `###`) · Cấu hình huấn luyện · Kết quả · Phân tích phản biện · Thảo luận và ý nghĩa nghiên cứu · Thuật ngữ (tuỳ chọn). Độ dài đích 85–100% tổng hai bản nháp.
- Kiểm kê và báo cáo gộp tự động: `scripts/merge_check.py <slug>` (stdlib) lập kiểm kê (câu, bullet, bảng, hình kèm chú thích, công thức), đối chiếu từng mục với bản gộp (GIỮ, GỘP, BỎ; GỘP và sửa câu nối khai trong `_sources/merge-map.json`), kiểm tra câu rào còn đứng cạnh đúng câu trước và sau, kiểm tra số lạ, ghi `<slug>-merge-report.md`; thoát mã 1 khi còn mục chưa xử lý, số lạ hoặc mất câu rào. Lý do BỎ hợp lệ duy nhất là "trùng hoàn toàn", ngoại lệ tường minh là link chéo giữa hai bản.
- Linter: kind `doc` (luật như Deep Dive, H2 theo skeleton gộp, ngân sách 3.800–5.200 từ, bỏ L-21 và L-23); `lint_slug` ưu tiên `<slug>.md`, paper chưa gộp vẫn lint cặp cũ. Renderer: `build_pdf.py` dựng `<slug>.pdf` với header "tên ngắn · Phân tích"; thêm `KEEP_NEXT_MIN`, `MAX_FIG_H` và hình nổi đã có từ DEC-020.
- Làm thử trên AlexNet. `attention-is-all-you-need` giữ cặp nháp đến khi người dùng duyệt cách gộp; ResNet vẫn ở layout cũ.
Reason: Người dùng yêu cầu một tài liệu thống nhất thay cho hai PDF: người mới đọc phần mở đầu mỗi mục là đủ hiểu, researcher đọc tiếp phần sau cùng mục, không mất thông tin nào của hai bản.
Evidence: AlexNet: Overview 1.605 từ + Deep Dive 3.564 từ (wc) gộp thành `alexnet.md` 4.958 từ (96%); kiểm kê 231 mục: 213 GIỮ nguyên văn, 4 GIỮ có sửa câu nối, 11 GỘP, 3 BỎ (link chéo); 34 câu rào, chỉ 1 câu đổi câu đứng trước (câu trước đã GỘP vào câu mở đầu overview) và 2 nhãn đổi phạm vi có chủ đích; không có số lạ; lint 0 error, 0 warn; PDF 11 trang, đã mở xem.
Impact: `prompt.md` (đầu file, §9), `guide.md` (§2 bước 7b, 8, 9; §3; §5; §8), README, AGENTS; `scripts/lint_guide.py`, `scripts/build_pdf.py`, `scripts/merge_check.py` (mới); `results/alexnet/` (`alexnet.md`, `alexnet.pdf`, `alexnet-merge-report.md`, `_sources/`); hai PDF cũ của AlexNet chuyển vào `_sources/`.

## DEC-022 — Làm theo lô năm paper đầu của Section 1 và thư mục giao cuối `final_result/`

Date: 2026-11-03
Decision:
- Người dùng yêu cầu làm 5 paper đầu của Section 1 mỗi lượt (lượt này: P1.1 LeNet, P1.3 VGG, P1.4 GoogLeNet, P1.5 ResNet, cộng AlexNet đã có). Cả năm paper được đặt `in_progress` cùng lúc trong `plan.md` và chỉ chuyển `completed` khi người dùng duyệt; quy tắc "chỉ một paper `in_progress`" của AGENTS và `plan.md` không áp dụng cho lô này.
- Thư mục giao cuối: `final_result/paper_explain/<Tên>.pdf` (tài liệu phân tích đã build) và `final_result/paper_original/<Tên>.pdf` (paper gốc, chép từ `papers/<slug>/paper.pdf`), cùng tên dễ nhận biết: `AlexNet`, `LeNet`, `VGG`, `GoogLeNet`, `ResNet`. Thư mục này là bản giao cuối; `results/<slug>/` và `papers/<slug>/` vẫn là nguồn.
- `results/resnet/` làm lại từ đầu theo DEC-018/019/021, thay thử nghiệm template hai file cũ (DEC-017).
- `scripts/merge_check.py`: `[Mm]ục N` được chuẩn hoá không phân biệt hoa thường; câu rào không còn nguyên văn nhưng là mục `GỘP` trong `merge-map.json` được tính là đã xử lý và liệt kê ở "Câu rào đã GỘP vào câu giữ lại" để đọc lại.
- `scripts/build_pdf.py`: lệnh `\mathbf x`, `\mathcal F`, `\mathrm x`, `\mathit x`, `\mathbb x` không có ngoặc nhọn được chuẩn hoá thành `\mathbf{x}` trước khi dựng (mathtext không nhận dạng không ngoặc; paper ResNet dùng dạng này).
Reason: Người dùng yêu cầu áp dụng quy trình cho Section 1 theo lô và gom bản giao cuối vào một chỗ dễ lấy.
Evidence: LeNet 6.562 từ (96% của hai nháp), 14 trang, 271 mục (259 GIỮ, 10 GỘP, 2 BỎ); VGG 5.366 từ (93%), 11 trang; GoogLeNet 5.251 từ (94%), 11 trang; ResNet 5.689 từ (94%), 12 trang; cả năm lint 0 error, merge_check exit 0, đã mở xem đủ trang PDF. md5 các PDF trong `final_result/` khớp bản trong `results/` và `papers/`.
Impact: `final_result/` (mới); `results/gradient-based-learning-applied-to-document-recognition/`, `results/vgg/`, `results/inception-googlenet/`, `results/resnet/` (mới hoặc viết lại); `papers/vgg/`, `papers/inception-googlenet/` (tải và chuyển); `scripts/merge_check.py`, `scripts/build_pdf.py`; `plan.md`, `working.md`, `questions.md`, README, AGENTS, `guide.md`.

## DEC-023 — Viết thẳng một tài liệu, giữ phong cách hai lớp trong từng mục

Date: 2026-11-04
Decision:
- Từ paper kế tiếp, Editorial viết `results/<slug>/<slug>.md` trong một lần gọi từ research file. Bỏ hai bản nháp `-overview.md`, `-deep.md`, thư mục `_sources/`, `merge-map.json`, `-merge-report.md` và bước `merge_check.py`. Skeleton H2 của tài liệu gộp (DEC-021) giữ nguyên, nên L-09 kind `doc` không đổi.
- Phong cách của Overview và Deep Dive được giữ bằng hai lớp ngay trong mỗi mục (mục 1 đến 6 và mỗi kỹ thuật cốt lõi): **lớp nền** đứng trước (vấn đề cơ bản, vì sao cách đơn giản chưa đủ, ý tưởng ở mức trực giác; không bảng, không bằng chứng chi tiết, tối đa 2 số ablation cho tất cả đoạn mở đầu, tối đa 2 phép ví von) rồi **lớp phân tích** (cấu hình, cơ chế, bằng chứng, đánh giá; không ví von; không định nghĩa lại điều lớp nền đã nói). Mục Phân tích phản biện chỉ có lớp phân tích. Claim `external-claim` và `hypothesis` chỉ ở lớp phân tích; lớp nền chỉ nêu tên công trình.
- `prompt.md`: viết lại phần đầu, §2 (bảng "Được dùng ở"), §3 (bậc thang năm bước và luật giữa hai lớp), §4 (template một tài liệu, bảng nền/phân tích theo từng H2, khung bốn bước, hình và công thức), §5 (bổ sung theo lớp thay bổ sung riêng cho Deep Dive), tên các few-shot, §7 (bảng luật), §9 (quy trình viết một lần; tài liệu cũ). Người dùng cho phép sửa `prompt.md` trong yêu cầu này (ngoại lệ thứ tư của DEC-008).
- `scripts/lint_guide.py`: thêm L-29 (warn): mục 1 đến 6 hoặc một kỹ thuật cốt lõi không mở bằng đoạn văn; L-21 kind `doc` (warn) đếm số ablation trong các đoạn mở đầu; giới hạn ví von của kind `doc` đổi từ 1 sang 2 cho khớp prompt. `scripts/merge_check.py` giữ lại, chỉ phục vụ năm tài liệu của DEC-022.
- Năm tài liệu của DEC-022 giữ nguyên, không làm lại. Chạy lại linter trên chúng sẽ báo thêm L-21 (VGG) và L-29 (GoogLeNet, ResNet, LeNet); các lint-report đã ghi chưa chạy lại.
Reason: Người dùng hỏi vì sao viết hai bản rồi gộp thay vì viết thẳng. Hai bản nháp là di sản của DEC-018/019; DEC-021 chỉ cần một tài liệu và chọn cách ít đụng pipeline nhất. Viết hai lần tốn công (hai lượt lint, 230 đến 270 mục kiểm kê mỗi paper, lỗi riêng của khâu gộp: hình trùng, câu rào lệch chỗ, câu nối) và làm số từ phình, LeNet và ResNet vượt ngân sách L-15. Rủi ro của viết một lần (DEC-019: hai lớp lẫn vào nhau) được giảm bằng cấu trúc cố định lớp nền trước, lớp phân tích sau trong từng mục, và bằng L-21 và L-29.
Evidence: `lint_guide.py` chạy trên năm tài liệu hiện có: L-29 bắt đúng 1 mục ở GoogLeNet (dòng 96, hình đứng ngay sau heading kỹ thuật), 1 ở ResNet, 2 ở LeNet; L-21 bắt 3 số ablation ở các đoạn mở đầu của VGG; AlexNet không báo; cả năm vẫn 0 error.
Impact: `prompt.md`, `guide.md` (bước 7, 8, 9, §3, §4, §5, §8), `AGENTS.md`, README, `scripts/lint_guide.py`, `working.md`, `changelog.md`. Chưa có paper nào viết theo quy trình mới; P1.6 là paper đầu tiên.

## DEC-024 — Chia `results/` và `papers/` thành thư mục nhóm theo section của `papers.md`

Date: 2026-11-04
Decision:
- `results/<slug>/` đổi thành `results/<NN-group>/<slug>/` và `papers/<slug>/` đổi thành `papers/<NN-group>/<slug>/`. `<NN-group>` là số section hai chữ số cộng tên ngắn: `01-cnn-deeplearning`, `02-object-detection-segmentation`, `03-attention-transformer-nlp`, `04-optimization-transformer-blocks`, `05-vit-self-supervised-vision`, `06-generative-ai`, `07-scaling-foundation-llm`, `08-llm-training-alignment-adaptation`, `09-vision-language-multimodal`, `10-retrieval-augmented-agents`, `11-ai-systems-efficient-training`, `12-scientific-ai`, `13-deepseek-llm-code`, `14-deepseek-vision-multimodal`, `15-deepseek-moe-efficient-llm`, `16-deepseek-infra-training-systems`, `17-deepseek-frontier-architecture`, `18-efficient-sequence-modeling`, `19-llm-open-weight-ecosystem`, `20-multimodal-foundation-models`. Cả 20 thư mục nhóm được tạo sẵn ở cả hai nơi. Tiền tố số giữ thứ tự section khi liệt kê.
- Slug giữ nguyên và vẫn là khoá (manifest, lệnh script, tên file). Nhóm của một slug là section của ID đầu tiên của slug trong `plan.md` (P7.4 = P18.1 → `07-scaling-foundation-llm`).
- `scripts/fetch_papers.py` có `SECTION_DIRS`, `section_dir`, `group_of`, `paper_folder`, `result_folder`; `paper_to_md.py`, `paper_pdf.py`, `lint_guide.py`, `build_pdf.py`, `merge_check.py` dùng chúng, không còn ghép `results/<slug>` tay. Slug không có trong `plan.md` (thư mục thử nghiệm `results/_selftest/`) vẫn chạy được nếu nằm thẳng dưới `results/`.
- Di chuyển: `alexnet`, `gradient-based-learning-applied-to-document-recognition`, `vgg`, `inception-googlenet`, `resnet` vào nhóm `01-cnn-deeplearning` (cả `papers/` và `results/`); `attention-is-all-you-need` vào `03-attention-transformer-nlp`. `papers/manifest.json` nằm ở `papers/`, đường dẫn trong đó cập nhật bằng cách chạy lại `fetch_papers.py --only` cho sáu ID (file đã có nên bỏ qua tải). `final_result/` giữ phẳng (`paper_explain/<Tên>.pdf`, `paper_original/<Tên>.pdf`).
- Đường dẫn trong `AGENTS.md`, README, `guide.md`, `prompt.md`, `plan.md`, `working.md`, `overview.md`, `questions.md`, các research file và docstring script được cập nhật. Các mục cũ của `decisions.md` và `changelog.md` giữ đường dẫn lúc đó.
Reason: Người dùng yêu cầu gom `results/` và `papers/` theo đề mục của `papers.md` để dễ tìm khi số paper lên ~134.
Evidence: `merge_check.py` chạy lại trên năm paper, exit 0 và số liệu giống trước; `lint_guide.py` và `build_pdf.py` chạy trên `vgg` (11 trang, 0 error, báo cáo lint giữ mục lý do chấp nhận); `paper_pdf.py render vgg 1`, `paper_to_md.py P1.3` (bỏ qua vì đã có), `fetch_papers.py --dry-run` chạy đúng; md5 các PDF trong `final_result/` khớp bản trong `results/` và `papers/` (VGG chép lại sau khi dựng lại).
Impact: toàn bộ `results/` và `papers/`; `scripts/fetch_papers.py`, `paper_to_md.py`, `paper_pdf.py`, `lint_guide.py`, `build_pdf.py`, `merge_check.py`; `AGENTS.md`, README, `research-guide-loop/*.md`.

## DEC-025 — Tải toàn bộ papers; P20.1 dùng blog post gốc thay link arXiv sai

Date: 2026-11-06
Decision:
- Người dùng yêu cầu tải tất cả paper trong `papers.md`, link lỗi thì tìm link đúng. Đã chạy `fetch_papers.py --arxiv-src` cho 133 paper (0 failed), rồi P20.1.
- P20.1: URL `https://arxiv.org/pdf/2406.16837` (sai, là paper khác) đổi thành blog post gốc `https://llava-vl.github.io/blog/2024-01-30-llava-next/` ở cả `papers.md` và `plan.md`; status `blocked` → `planned`.
Reason: LLaVA-NeXT (Liu et al., 2024-01-30) chỉ công bố dưới dạng blog post, không có paper arXiv đúng title (Q-014).
Evidence: tiêu đề trang đã tải = "LLaVA-NeXT: Improved reasoning, OCR, and world knowledge | LLaVA"; kiểm tra tiêu đề trang 1–2 của 133 PDF/HTML so với title trong `papers.md`: 0 lệch (≥70% từ khoá title khớp).
Impact: `papers.md` (1 URL), `plan.md` (P20.1), `papers/20-multimodal-foundation-models/llava-next/paper.html`. Nguồn là blog, không phải paper bình duyệt: research file phải ghi rõ.


## DEC-026 — Sửa 14 tài liệu Section 1 theo review độ dễ hiểu; năm tài liệu DEC-022 ra khỏi merge_check

Date: 2026-11-06
Decision:
- Áp dụng toàn bộ phát hiện P1/P2/P3 của review câu chữ vào P1.1 đến P1.14. Định nghĩa phổ thông cần thêm (MAC, stride, BN, top-k error, mIoU…) được ghi vào research file dưới dạng `textbook`, không đổi số.
- Năm tài liệu của DEC-022 sửa trực tiếp trên `<slug>.md`; `merge_check.py` không chạy lại trên chúng. `_sources/` và `*-merge-report.md` giữ nguyên làm lịch sử. Chúng cũng thoát DEC-023 "giữ nguyên, không làm lại" cho phần câu chữ.
- Warn L-15 (vượt ngân sách từ) được chấp nhận ở 5 tài liệu vì lớp nền dài hơn; lý do ghi trong `lint-report.md`.
Reason: Người dùng yêu cầu review độ dễ hiểu của câu chữ và bậc thang đơn giản đến phức tạp, rồi sửa hết.
Evidence: `lint_guide.py` 14/14 0 error (chạy lại sau khi sửa); PDF mỗi bài đã xem từng trang; `final_result/paper_explain/*.pdf` trùng byte với `results/.../<slug>.pdf`.
Impact: 14 `<slug>.md`, `<slug>.research.md`, `lint-report.md`, `.pdf`; `final_result/paper_explain/`.

## DEC-027 — `final_result/` chia theo thư mục nhóm như `results/` và `papers/`

Date: 2026-11-06
Decision: `final_result/paper_explain/<Tên>.pdf` và `final_result/paper_original/<Tên>.pdf` đổi thành `final_result/paper_explain/<NN-group>/<Tên>.pdf` và `final_result/paper_original/<NN-group>/<Tên>.pdf`, dùng cùng `<NN-group>` của DEC-024 (ví dụ `01-cnn-deeplearning`). Thay phần "giữ phẳng" của DEC-022 và DEC-024. Tên file không đổi. Cả 20 thư mục nhóm được tạo sẵn (rỗng) trong cả hai thư mục để điền dần.
Reason: Người dùng muốn bản giao cuối cũng chia theo section của `papers.md`, như `results/` và `papers/`.
Evidence: 14 file mỗi thư mục nằm trong `01-cnn-deeplearning/`, so byte khớp `results/.../<slug>.pdf` và `papers/.../paper.pdf`. Không script nào tham chiếu `final_result/`.
Impact: `final_result/`; `AGENTS.md`, README, `guide.md`, `plan.md`, `working.md`.

## DEC-028 — Explain đọc độc lập; bỏ mã vị trí nguồn khỏi bản publish

Date: 2026-11-10
Decision:
- Sửa các điểm còn thiếu hoặc dễ hiểu sai trong 14 guide Section 1 và hai bản nháp Transformer. Giữ sự không rõ ràng của nguồn khi không thể xác định, không lấp bằng giả định.
- Bản publish không còn Sec/Table/Fig/Eq/Appendix hay bản dịch đánh số trỏ vào paper gốc. Thay bằng mô tả thí nghiệm và hình/bảng tự đủ; hình gốc vẫn được ghi nguồn, số hiệu để trong research. Áp dụng cả chữ nhúng trong hình tự vẽ.
- Quy tắc này thay chỉ dẫn vị trí nguồn/caption cũ của `prompt.md`. Giữ nguyên `prompt.md` và `papers.md` theo quy tắc read-only; cập nhật quy tắc vận hành ở `guide.md`.
- Không gộp hoặc tự nâng trạng thái Transformer: vẫn là cặp nháp, không đưa vào `final_result/`.
Reason: Người dùng yêu cầu sửa các phát hiện review và bỏ những mã tham chiếu người đọc không hiểu; explain phải là tài liệu đọc chính, không đòi mở paper gốc.
Evidence: 15 lệnh build theo slug tạo 16 PDF qua lint gate, 0 error; đã xem 186 trang. Đã sửa nhãn nhúng trong biểu đồ VGG/ResNet và phân số BN chạm dòng. Quét văn bản 16 bản Markdown/PDF không còn mã vị trí nguồn. 14 PDF giao cuối đã được cập nhật và xác nhận SHA-256 trùng bản trong `results/`.
Impact: 14 guide Section 1, cặp nháp Transformer, 15 research file và lint-report, 16 PDF, hai hình tự vẽ, `final_result/paper_explain/01-cnn-deeplearning/`; `guide.md`, `plan.md`, `working.md`, `changelog.md`. Giữ nguyên số liệu thí nghiệm; số giải thích/tự tính mới được ghi vào research.


### Bổ sung thực thi DEC-028 — 2026-11-11

- **DECISION:** Người dùng cho phép sửa trực tiếp `prompt.md` để đồng bộ quy tắc đọc độc lập. Sửa quy định Editorial, caption, khối prompt editor, ví dụ và bước tự kiểm tra; bỏ ghi chú ghi đè tạm thời ở workflow.
- **FACT:** Research vẫn bắt buộc lưu vị trí nguồn. Quy tắc không xoá nhãn trong hình gốc, không cấm tham chiếu nội bộ rõ đích, không đổi số liệu hay mức độ chắc chắn.
- **FACT:** Không thêm luật linter trong đợt này; rà mã vị trí nguồn là bước biên tập bắt buộc trước render, không được suy từ lint 0 error.

## DEC-029 — Sửa converter, errata có kiểm soát và dùng bản arXiv đầy đủ của SAM

Date: 2026-11-11
Decision:
- Người dùng cho phép sửa `papers.md` ngày 2026-11-11: P2.11 đổi từ ICCV sang `https://arxiv.org/pdf/2304.02643`, đồng bộ URL trong `plan.md`; giữ title, slug và status `planned`. Bản ICCV bị thay thế, không giữ lại.
- Sửa HTML converter tại nguồn: ảnh trong bảng, rowspan, bảng lồng, footnote, listing, số phương trình, lớp phủ SVG và TeX. Thêm `scripts/paper_errata.json` với số lần khớp bắt buộc cho lỗi tham chiếu FPN/DETR; cảnh báo nếu nguồn thay đổi.
- Tạo lại toàn bộ 134 `paper.md` sau smoke trên bản sao; sao lưu trước và khôi phục từng slug nếu chuyển đổi thất bại hoặc đổi engine ngoài dự kiến (ngoại lệ SAM pdf → html).
- Không sửa `\hat{b}_{\hat{\sigma}}(i)` của DETR: PDF cũng viết như vậy; Research phải ghi đây là lỗi gõ của nguồn.
Reason: Bản ICCV của SAM thiếu supplement được chính paper dẫn tới (B, C, E, F, H, appendix Table 4), engine PDF làm hỏng glyph. Các lỗi HTML converter lặp lại trên corpus; `paper.md` sinh tự động không được sửa tay.
Evidence:
- Tải P2.11 bằng `fetch_papers.py --only P2.11 --force --arxiv-src`: 1 ok, 0 failed; đã xem trang 1 bản arXiv, tiêu đề “Segment Anything”.
- Smoke nguồn thật trên bản sao: 13 ok, 0 failed; 31/31 tiêu chí đạt (rowspan, bảng lồng, footnote, listing qua `ast.parse`, số phương trình, TeX, ảnh, errata và SAM appendix). Các smoke cục bộ kiểm tra thêm số đếm errata, fence, pipe escape và lỗi JSON.
- Lần chạy `uv run scripts/paper_to_md.py --all --force`: 134 ok, 0 failed; log `/tmp/regen-2026-11-11.log`. Bản sao lưu `/tmp/papers-md-backup-2026-11-11.tar` chứa đủ 134 Markdown và figures, đã đối chiếu byte các Markdown trước khi chạy; engine cũ/mới lưu ở `/tmp/engines-before.txt` và `/tmp/engines-after.txt`.
- Rào chắn: chỉ SAM pdf → html được chấp nhận. `adam` cũng tự đổi pdf → html, nên đã khôi phục nguyên Markdown và figures cũ; chưa có các bản sửa converter, theo dõi Q-015. Các paper khác không đổi engine; corpus sau khôi phục có 127 html và 7 pdf.
- Quét lần đầu phát hiện thêm 19 hàng lỗi ở 6 paper do dấu `|` trong nội dung ô/code và toán display; 18 ảnh ở 5 paper bị bước cắt References xoá nhầm vì đứng sau bibliography nhưng trước heading kế tiếp. Đã sửa tổng quát ở serializer ô/toán trong ô và ranh giới bibliography HTML, không thêm errata ngữ nghĩa. Smoke trên bản sao Qwen2.5-Coder, s1, BLIP-2: 3 ok, 0 failed; code token render đúng, hình và Tables 7–9 của BLIP-2 còn nguyên. Tạo lại riêng 11 paper bị ảnh hưởng: 11 ok, 0 failed.
- Quét cuối đủ 134 paper: không còn cảnh báo `lệch cột`, `Erratum không khớp` hay `không được nhúng`; 2.786 file hình. `fetch_papers.py --dry-run` đọc đủ 134 paper / 135 entry, không lỗi URL.
- Giới hạn nguồn đã có từ bản sao lưu: GPT-3 có 12 ảnh trả HTTP 404, vẫn giữ URL ảnh và cảnh báo trong header; không phải ảnh đã tải rồi bị converter làm mất. Research phải xem các hình đó trong PDF.
- Có 27 paper mang cảnh báo tham chiếu tới khối gộp nhiều nhãn, liệt kê dưới đây. Số trong ngoặc là số tham chiếu trỏ tới khối, không phải số lỗi đã kết luận; Research phải đối chiếu từng câu với PDF. Không bổ sung errata cho paper chưa kiểm chứng.

| Slug | Khối mơ hồ (số tham chiếu) |
| --- | --- |
| `batch-normalization` | `S4.F3` (2) |
| `densenet` | `S4.T3` (1) |
| `resnet` | `S4.T5` (6); `A2.T11` (4); `S4.T8` (4) |
| `detr` | `S4.F5` (2) |
| `fpn` | `S5.T3` (31) |
| `rmsnorm` | `S6.T2` (2); `S6.T3` (1); `S6.T5` (2); `S6.T6` (3); `S6.T10` (2) |
| `beit` | `S3.T3` (2) |
| `ibot` | `A5.T18` (3); `S4.T3` (5); `S4.T5` (2); `S4.F6` (2); `A3.T12` (1); `A5.F12` (2) |
| `vit` | `S4.F4` (6) |
| `ddpm` | `S4.F4` (2) |
| `dit` | `S5.T3` (4) |
| `imagen` | `S4.T2` (2) |
| `mamba` | `S4.F5` (3); `S4.F9` (4); `S4.F11` (4); `S4.F14` (2); `S4.F16` (2) |
| `instructgpt` | `S3.T2` (5) |
| `clip` | `S7.T4` (2); `A1.F22` (2) |
| `rag` | `S4.T2` (4); `S4.T5` (2) |
| `react` | `S3.T1` (4); `S4.T4` (4) |
| `self-consistency-improves-chain-of-thought-reasoning-in-language-models` | `S3.T8` (4) |
| `tree-of-thoughts` | `S4.F3` (3); `S4.F5` (6) |
| `flashattention` | `S4.T6` (2) |
| `the-llama-3-herd-of-models` | `S3.F3` (4); `S5.T10` (2); `S5.T15` (3); `S5.F23` (2) |
| `zero` | `S9.F5` (4) |
| `deepseek-r1` | `A5.F16` (1) |
| `deepseek-v3-2` | `A2.T8` (7) |
| `deepseek-v4` | `S5.F12` (2) |
| `mamba-2` | `S9.F12` (5) |
| `phi-4-technical-report` | `S4.T8` (2) |

Impact: `scripts/paper_to_md.py`, `scripts/paper_errata.json`, `papers/`, URL P2.11 trong `papers.md` và `plan.md`; `guide.md`, `working.md`, `questions.md`, `changelog.md`. Không đổi nội dung guide đã xuất bản hay trạng thái paper.

## DEC-030 — Hai cổng kiểm chứng nội dung với paper gốc

Date: 2026-11-13
Decision:
- Thêm cổng A sau extract và xác minh nguồn, trước Research: đọc và đối chiếu toàn bộ `paper.md`/figures với đúng phiên bản PDF gốc, hoặc HTML gốc đã được chấp thuận khi không có PDF. Không chỉ kiểm trang mẫu hoặc tin cảnh báo converter.
- Thêm cổng B thành lượt kiểm chứng riêng sau Editorial, trước lint/build/giao bản mới: kiểm từng mệnh đề, mọi số liệu/công thức, câu văn, cơ chế, đóng góp, giới hạn và ý nghĩa nghiên cứu. Đối chiếu trực tiếp bản gốc và kiểm độ bao phủ hai chiều, không chỉ đối chiếu bản trích xuất hoặc research với nhau.
- Lưu bằng chứng hai cổng trong `<slug>.research.md`, gồm vị trí đối chiếu, sai lệch/cách sửa, phạm vi, ngày kiểm, dấu vân tay nguồn/đầu ra và kết quả `pass`/`fail`. Còn sai lệch hoặc phần chưa kiểm thì không đi tiếp. Thay nguồn/extract hoặc sửa bản giải thích/hình phải kiểm lại theo `guide.md` §2.3.
- Giữ phân loại `textbook` / `external-claim` / `hypothesis` và số tự tính: phần bổ sung phải có căn cứ đúng loại, không mâu thuẫn nguồn hay bị gán thành kết quả tác giả. "Khớp" nghĩa là bảo toàn nội dung, điều kiện và mức độ chắc chắn, không phải buộc văn xuôi tiếng Việt chép nguyên văn nguồn.
- Hai cổng là kiểm chứng có đọc nguồn và lưu bằng chứng của agent, không phải tính năng tự động mới của converter/linter/build. Lint 0 error, L-07 và L-08 không đủ chứng minh đúng nội dung. QA PDF phải bảo toàn bản Markdown đã qua cổng B.
- Áp dụng từ lần extract/giải thích/chỉnh sửa tiếp theo, kể cả file có sẵn chưa có bằng chứng. Không tự chứng nhận lại 134 bản extract hoặc các guide đã hoàn thành; giữ trạng thái lịch sử trong `plan.md`. Không sửa `prompt.md`/`papers.md` trong đợt này.
Reason: Người dùng yêu cầu thêm kiểm tra thông tin sau khi chuyển paper gốc sang Markdown và khi giải nghĩa paper; số liệu, câu văn, tư tưởng và ý nghĩa nghiên cứu phải khớp nguồn. Kiểm tra định dạng và sự hiện diện của chữ số không bắt được sai ngữ cảnh, diễn giải hoặc mức độ khẳng định.
Evidence: Workflow tại `guide.md` §2 có cổng A ở bước 4 và cổng B ở bước 8; §2.1–2.3 quy định phạm vi, bằng chứng, chặn tiến trình và kiểm lại; §5 và quy tắc giao bản cuối yêu cầu hai cổng còn hiệu lực. Smoke Markdown bằng thư viện đã khoá version: 7 tài liệu render thành công, các bảng đều khớp cột, bảng quy trình đủ 12 bước đúng thứ tự, mẫu bằng chứng/Definition of Done/ba sơ đồ đầu vào giữ đủ hai cổng. Chưa thực hiện kiểm chứng lại nội dung các paper trong đợt sửa workflow này.
Impact: `research-guide-loop/guide.md`, `overview.md`, `working.md`, `decisions.md`, `changelog.md`; `README.md`, `AGENTS.md`. Không đổi code, publish files, `papers.md`, `prompt.md`, trạng thái paper hoặc bằng chứng nghiên cứu lịch sử.

## DEC-031 — Độ dài và số câu không phải tiêu chí chất lượng

Date: 2026-11-20
Decision:
- Số từ, số câu, độ dài câu và số ngoặc của bản giải thích (cảnh báo L-11, L-13, L-15) không phải tiêu chí chất lượng. Tiêu chí duy nhất là dễ hiểu với người đọc và thông tin chính xác theo nguồn (cổng B).
- Cảnh báo độ dài vẫn hiện trong `lint-report.md`; mỗi cảnh báo được chấp nhận kèm lý do, không cắt hay chia nhỏ nội dung chỉ để hết cảnh báo. Chỉ sửa câu khi chính câu đó khó đọc hoặc dễ hiểu sai.
- Không sửa `lint_guide.py`, `prompt.md` hay các guide đã bàn giao trong đợt này.
Reason: Người dùng nêu rõ sau khi bàn giao P2.10 và P2.11 (L-15 vượt ngân sách 7.704 và 9.159 từ): số lượng từ hay câu không quan trọng, quan trọng là dễ hiểu và chính xác.
Evidence: `results/02-object-detection-segmentation/detr/lint-report.md` và `segment-anything/lint-report.md` ghi L-15 là cảnh báo đã chấp nhận.
Impact: Cách xử lý warn L-11/L-13/L-15 ở các paper sau; không đổi code hay trạng thái paper.

## DEC-032 — Đánh số PDF giao theo năm xuất bản trong từng nhóm

Date: 2026-11-25
Decision: Trong cả `paper_explain/` và `paper_original/`, mỗi nhóm đánh số `1-`, `2-`, … theo năm xuất bản tăng dần và dùng cùng tên file cho mỗi cặp. Ưu tiên năm kỷ yếu/tạp chí chính thức đầu tiên, nếu không có thì dùng năm công bố công khai đầu tiên. Cùng năm dùng thứ tự ID trong `plan.md`. Chèn paper mới vào giữa thì đánh lại số cả hai bên; không đổi thứ tự backlog.
Reason: Người dùng muốn theo dõi tiến trình nghiên cứu từ cũ đến mới ngay trong từng thư mục giao.
Evidence: Các năm kỷ yếu khác năm arXiv trong guide: [GoogLeNet — CVPR 2015](https://openaccess.thecvf.com/content_cvpr_2015/html/Szegedy_Going_Deeper_With_2015_CVPR_paper.html), [ResNet — CVPR 2016](https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html), [DenseNet — CVPR 2017](https://openaccess.thecvf.com/content_cvpr_2017/html/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.html), [ResNeXt — CVPR 2017](https://openaccess.thecvf.com/content_cvpr_2017/html/Xie_Aggregated_Residual_Transformations_CVPR_2017_paper.html), [SENet — CVPR 2018](https://openaccess.thecvf.com/content_cvpr_2018/html/Hu_Squeeze-and-Excitation_Networks_CVPR_2018_paper.html). MobileNet dùng [bản arXiv 2017](https://arxiv.org/abs/1704.04861).
Impact: Đổi tên 28 cặp PDF đã giao; không đổi nội dung, slug hoặc trạng thái paper. Tên cũ trong các ghi chép nghiệm thu theo ngày là lịch sử; quy tắc hiện hành ở `guide.md` §3.

## DEC-033 — Dạy lại được trước khi phân tích sâu

Date: 2026-11-25
Decision:
- Mở từ bản chất vấn đề: cách cũ vướng ở đâu, paper đổi thao tác nào, ví dụ đi từ đầu vào đến đầu ra. Giới thiệu tên kỹ thuật sau khi thao tác đã rõ. Lớp nền phải đủ dễ để dạy lại ý chính cho trẻ 5 tuổi, không đòi hiểu công thức.
- Giữ thuật ngữ kỹ thuật tiếng Anh chuẩn, một tên chính cho mỗi khái niệm; dùng tiếng Việt tự nhiên để giải thích. Dùng dấu mốc `Phân tích kỹ thuật.` trong cùng bản, không tạo đầu mục H2 mới hay hai bản riêng.
- Bắt buộc kiểm dạy lại và rà thuật ngữ trước cổng B; ghi lời kể ngắn và kết quả trong research. Không thay cổng A/B hoặc coi lint sạch là bằng chứng dễ hiểu. Áp dụng khi viết mới hoặc khi được yêu cầu biên tập lại, không tự mở lại paper đã giao.
Reason: Người dùng thấy bản Explain dồn nhiều thuật ngữ, Việt hóa khó hiểu và đổi cách gọi. Chuẩn mới là “If I cannot teach it, I don't understand it.”
Evidence: `prompt.md` §3–6 và `guide.md` §2.4. Smoke render 5 tài liệu workflow, giữ thứ tự 12 bước. Ví dụ ResNet trong bản tạm lint 0 error, không L-29; PDF giữ dấu mốc in đậm sau ví dụ.
Impact: Chuẩn Editorial, runbook và tài liệu hướng dẫn. Không đổi code, paper, Markdown/PDF đã xuất bản hoặc trạng thái backlog.

## DEC-034 — Project riêng `paper-vlm` với backlog, tracker và thư mục kết quả riêng

Date: 2026-11-30
Decision:
- Danh sách 15 paper cho dự án DINOv3 nằm ở `research-guide-loop/paper-vlm.md` (nguyên văn người dùng cung cấp), chia 3 session theo 3 mục của danh sách; sau khảo sát thêm 4 paper nền nên tổng 19 (session 1: 7, session 2: 7, session 3: 5). Tracker riêng `paper-vlm/plan.md` (ID `V<session>.<số>`, V1.1–V3.5); nguồn ở `paper-vlm/papers/<NN-group>/<slug>/`, sản phẩm ở `paper-vlm/results/<NN-group>/<slug>/`, bản giao cuối ở `paper-vlm/paper-vlm-result/{paper_explain,paper_original}/<NN-group>/<##>-<Tên>.pdf`, trong đó `<##>` là thứ tự đọc toàn cục 01–19 (không theo năm xuất bản như DEC-032). Ba nhóm: `01-foundations-patch-features`, `02-continued-pretraining-domain-shift`, `03-relational-anchors-controls`. Khảo sát độ phủ và độ khó ở `paper-vlm/survey.md`. Không sửa `papers.md`, `plan.md` chính hay `prompt.md`.
- Bốn paper bổ sung (người dùng đồng ý thêm các bài thực sự cần thiết): Vision Transformers Need Registers (05), ADE20K (06), Self-Supervised Models are Continual Learners (08), LoRA (11). Chọn theo khảo sát: các khái niệm này được paper trong danh sách giả định nhưng không bài nào dạy.
- Script nhận biến môi trường `CV_PROJECT=paper-vlm` để đổi gốc `papers/`, `results/` và tracker; không đặt biến thì hành vi cũ giữ nguyên. Quy trình, cổng A/B, kiểm dạy lại, Definition of Done và `prompt.md` áp dụng như cũ.
- ViT, DINO, iBOT cũng nằm trong backlog chính (P5.1, P5.6, P5.11, vẫn `planned`); bản trong `paper-vlm/` là bản độc lập, không đổi trạng thái các ID đó.
Reason: Người dùng yêu cầu xử lý các paper này vào thư mục riêng `paper-vlm`, theo workflow hiện hành.
Evidence: `scripts/fetch_papers.py` (`PROJECT`, `PROJECT_SECTION_DIRS`, `PLAN_ROW`); `--dry-run` liệt kê 15 paper ở project và 134 ở chế độ mặc định; `paper_folder`/`result_folder` trả về đúng thư mục nhóm ở cả hai chế độ.
Impact: Cách gọi script cho project này; backlog chính và `final_result/` không đổi.

## DEC-035 — Mở rộng backlog thêm 20 paper, chèn theo thứ tự năm và đánh số lại ID

Date: 2026-12-14
Decision:
- Thêm 20 paper vào `papers.md` và `plan.md`, tất cả ở trạng thái `planned`: Section 9 gồm ALIGN, Flamingo, SigLIP, Florence-2; Section 2 thêm FCN; Section 3 thêm ELMo; Section 5 thêm DINOv2; Section 6 thêm StyleGAN, VQ-GAN, DALL-E; Section 7 thêm PaLM; Section 8 thêm PPO và Constitutional AI; Section 10 thêm Generative Agents và Self-RAG; Section 15 thêm DeepSeekMoE; Section 18 thêm RWKV; Section 19 thêm DataComp-LM; Section 20 thêm Qwen-VL và Molmo.
- Chèn mỗi paper theo thứ tự năm công bố trong section và đánh số lại ID từ điểm chèn; thứ tự tương đối của các paper cũ giữ nguyên, slug không đổi. Entry trùng Mamba đổi từ P7.4 = P18.1 thành P7.5 = P18.2; DEC-005 giữ nguyên hiệu lực, chỉ đổi số hiệu.
- Section 2 và Section 3 mở lại vì FCN (P2.2) và ELMo (P3.3) chưa làm: hoàn thành hiện là 11/12 và 9/10. Các phần tử `final_result` của hai nhóm này đánh số lại theo DEC-032 (Section 2: số 2–11 thành 3–12; Section 3: số 3–9 thành 4–10, cả `paper_explain` lẫn `paper_original`).
- Tải đủ 20 bản gốc bằng `fetch_papers.py --arxiv-src`; riêng `siglip` không có LaTeX source trên arXiv (e-print trả PDF) nên chỉ có `paper.pdf`.
Reason: Người dùng yêu cầu bổ sung 4 paper cho nhánh Vision-Language, rà và bổ sung thêm các paper còn thiếu ở các section khác, tải bản gốc và đổi cả số thứ tự.
Evidence: Title và URL từng paper mới đối chiếu trang arXiv gốc khi lập danh sách; `fetch_papers.py --only` tải 20/20 đạt, 0 failed; `--dry-run` toàn bộ exit 0 với kết quả 154 unique papers (155 entries); cả 20 folder `papers/` đều có `paper.pdf`.
Impact: Tổng backlog từ 134 lên 154 paper duy nhất (135 lên 155 entry, lệch 1 do entry trùng Mamba theo DEC-005). Thay đổi ở `papers.md`, `plan.md`, `papers/`, `final_result/` nhóm 02 và 03, `results.md`, `guide.md`, `working.md`, `AGENTS.md` và ví dụ ID trong `fetch_papers.py`, `paper_to_md.py`. Không đổi nội dung guide đã bàn giao hay trạng thái của chúng; các ghi chép lịch sử trong `changelog.md` và `decisions.md` giữ nguyên ID tại thời điểm ghi.
