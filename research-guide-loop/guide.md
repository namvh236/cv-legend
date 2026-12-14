# Guide — Runbook xử lý một paper

> Runbook vận hành (DEC-006). `prompt.md` quy định nội dung và văn phong của bản giải thích; file này quy định quy trình, naming, QA và cập nhật state.

## 1. Bắt đầu phiên làm việc

1. Đọc `overview.md` → `plan.md` → `working.md`.
2. Nếu `working.md` có paper `in_progress` → tiếp tục paper đó.
3. Nếu không → chọn paper `planned` đầu tiên trong tracker của `plan.md` (DEC-002).
4. Kiểm tra `questions.md` có câu hỏi liên quan paper đó (cột `related_papers`).

## 2. Quy trình cho 1 paper

Hai giai đoạn độc lập (DEC-018): **Research** (bước 5–6, ghi nội bộ) và **Editorial** (bước 7–10, một bản giải thích; DEC-023). Editorial có lượt **kiểm dạy lại** ở bước 7 (DEC-033) trước cổng B. Hai cổng đối chiếu nguồn (DEC-030) vẫn ở bước 4 và 8; không thay cổng kiểm chứng công trình ngoài paper ở bước 6.

| Bước | Việc | Cập nhật state |
| --- | --- | --- |
| 1 | Đánh dấu paper `in_progress` | `plan.md` (status), `working.md` (current paper/task) |
| 2 | Chuẩn bị nguồn ở `../papers/<NN-group>/<slug>/` (DEC-010, DEC-012, DEC-024). Chưa có `paper.pdf`/`paper.html` → `python3 scripts/fetch_papers.py --only <ID>`. Chưa có `paper.md` → `uv run scripts/paper_to_md.py <ID>` | — |
| 3 | Xác minh nguồn khớp title/tác giả trong `papers.md`. Không khớp → ghi `questions.md`, không tự đổi nguồn khi chưa có decision | `questions.md` nếu có lệch |
| 4 | **Cổng A — kiểm chứng bản trích xuất** (§2.1): đọc toàn bộ `paper.md` và `figures/`, đối chiếu với bản gốc trước khi dùng làm đầu vào Research. Chỉ đi tiếp khi có kết quả `pass` kèm bằng chứng; không coi converter chạy thành công hoặc header hết cảnh báo là đã đúng nội dung | Khởi tạo mục "Kiểm chứng bản trích xuất" trong `<slug>.research.md`; đang dở thì ghi phạm vi đã kiểm và phần còn lại trong `working.md` |
| 5 | **Research:** viết `../results/<NN-group>/<slug>/<slug>.research.md` theo `prompt.md` §1: phạm vi đọc, số liệu kèm vị trí, số tự tính đã chạy bằng script, suy luận, chỗ không nhất quán, cơ chế và ví dụ hoặc luồng cụ thể cho ý chính và các kỹ thuật cốt lõi. Tách số minh họa (nếu có) khỏi số paper báo cáo. Lập bảng "Đăng ký claim ngoài paper" | `<slug>.research.md` |
| 6 | **Phân loại tri thức và cổng kiểm chứng** (`prompt.md` §2): kiến thức giáo khoa (`textbook`) không cần verify; giả thuyết (`hypothesis`) phải hợp lý và không mâu thuẫn số liệu; claim về công trình khác (`external-claim`) phải được kiểm chứng bằng cách đọc nguồn gốc (toàn văn, tài liệu chính thức, mã nguồn), ghi `verified` kèm nguồn và vị trí. Không kiểm chứng được → `unverified` kèm "từ khoá chặn"; claim đó không được vào bản publish | — |
| 7 | **Editorial + kiểm dạy lại** (DEC-023, DEC-033): viết thẳng một `<slug>.md`, theo thứ tự H2 của `prompt.md` §4. Mở bằng vấn đề, điểm vướng và thay đổi cụ thể; cho thấy thao tác trước khi gọi tên. Giữ tên kỹ thuật tiếng Anh và dùng tiếng Việt để giải thích (`prompt.md` §5). Đánh dấu chỗ chuyển lớp; dùng ít nhất 2 hình gốc hoặc tự vẽ trong `figures/`. Sửa ngay trong cùng bản đến khi đạt lượt kiểm §2.4 | `<slug>.md`; ghi mục "Kiểm dạy lại" trong `<slug>.research.md` |
| 8 | **Cổng B — kiểm chứng bản giải thích** (§2.2): chỉ bắt đầu khi đã qua lượt kiểm dạy lại. Đối chiếu toàn bộ `<slug>.md` và hình với bản gốc, không chỉ với research hay `paper.md`; kiểm mọi số liệu, câu văn, tư tưởng và ý nghĩa nghiên cứu. Chỉ đi tiếp khi có kết quả `pass` kèm bằng chứng | Mục "Đối chiếu bản giải thích với nguồn" trong `<slug>.research.md` |
| 9 | **Linter:** `uv run scripts/lint_guide.py <slug> --round N` (N = 1..3). Có `error` → sửa rồi chạy lại; sau 3 vòng vẫn lỗi thì dừng, không render, ghi lý do ở `working.md`. Ghi lý do chấp nhận mỗi `warn` còn lại vào `lint-report.md`; không rút bớt giải thích chỉ để hết cảnh báo độ dài (DEC-031). Sửa nội dung thì kiểm lại theo §2.3 và §2.4 trước khi build | `lint-report.md` |
| 10 | **Renderer:** chỉ khi lượt kiểm dạy lại, cổng A/B và lint đều đạt mới chạy `uv run scripts/build_pdf.py <slug>`. Mở PDF, kiểm nghiệm thu theo `prompt.md` §8: phần mở đầu, dấu mốc và ví dụ theo được như trong Markdown; không mất hoặc đổi nghĩa câu, số, công thức, bảng hay hình. Nếu phải sửa nội dung, quay lại bước 7–9 theo phạm vi bị ảnh hưởng | — |
| 11 | Chạy QA checklist (§5) | — |
| 12 | Cập nhật state theo §6 | `plan.md`, `working.md`, `results.md`, `questions.md`, `changelog.md` |

Không đủ điều kiện hoàn thành (không tải được PDF, nguồn sai, ...) → status `blocked`, ghi lý do ở `working.md` + `questions.md`, chuyển paper kế tiếp.

### 2.1. Cổng A — `paper.md` phải trung thành với bản gốc (DEC-030)

Thực hiện ngay sau chuyển đổi và xác minh danh tính nguồn, trước Research; áp dụng cho cả engine `pdf` và `html`, cả file có sẵn nhưng chưa có bằng chứng kiểm chứng. Đối chiếu với **`paper.pdf` gốc**, không chỉ so với HTML arXiv hoặc text trích lại từ cùng converter. Nếu công trình chỉ có nguồn HTML đã được chấp thuận, dùng `paper.html` gốc và ghi rõ không có PDF.

1. **Chốt phiên bản:** ghi tên file, phiên bản/nguồn, SHA-256 của bản gốc và `paper.md`, cùng danh sách hình đã kiểm. HTML arXiv phải khớp phiên bản PDF đang dùng; có khác biệt thì chưa được mặc nhiên coi là hai bản tương đương.
2. **Kiểm tra đầy đủ, không lấy mẫu:** đọc và đối chiếu từng trang/đoạn với Markdown, bao gồm phụ lục/supplement thuộc phiên bản nguồn. Kiểm tra đủ mục, thứ tự đoạn/cột, câu văn và mạch lập luận; không mất, lặp hoặc ghép nhầm nội dung. References được chủ động bỏ theo converter không phải lỗi, nhưng hình/bảng/văn bản sau References vẫn phải còn.
3. **Đối chiếu mọi dữ liệu và cấu trúc mang thông tin:** số, dấu, đơn vị, chỉ số, công thức và số phương trình; từng hàng/cột/ô/header của bảng; hình, legend và caption; footnote, listing, tham chiếu hình/bảng/phụ lục. Mỗi số phải gắn đúng đối tượng, thí nghiệm và điều kiện, không chỉ xuất hiện đúng chữ số. Với PDF, xem trang render để xác minh ký hiệu và bố cục; không dùng text extract làm bằng chứng duy nhất. Số đọc từ đồ thị phải ghi "xấp xỉ".
4. **Xử lý mọi cảnh báo:** kiểm tra từng cảnh báo LaTeXML, glyph, ảnh thiếu, lệch cột, errata không khớp và tham chiếu mơ hồ, kể cả lỗi không có cảnh báo. Không thay kiểm chứng nội dung bằng việc chạy linter. Phân biệt lỗi chuyển đổi với lỗi gõ/mâu thuẫn vốn có trong nguồn; lỗi của nguồn phải giữ dấu vết và ghi đúng vị trí, không tự sửa ý tác giả.
5. **Sửa và kiểm lại:** lỗi extract phải sửa ở converter hoặc errata có bằng chứng rồi tạo lại `paper.md`; không sửa tay file sinh tự động. Kiểm lại phần sửa và mọi nội dung liên quan. Thiếu nguồn, không đọc được hoặc chưa giải quyết được sai lệch nội dung thì kết quả `fail`: không chuyển sang Research/Editorial, ghi lý do ở `working.md` và `questions.md`; áp dụng quy tắc `blocked` của §2 nếu không thể tiếp tục.

Lưu bằng chứng ngay trong mục **"Kiểm chứng bản trích xuất"** của `<slug>.research.md` (khởi tạo mục này trước phần Research, không tạo thêm file trạng thái):

| Vị trí trong bản gốc | Vị trí trong `paper.md` / hình | Nội dung đã kiểm | Sai lệch và cách xử lý | Kết quả |
| --- | --- | --- | --- | --- |

Mỗi trang hoặc đoạn/mục có một dòng bao phủ; các sai lệch và số/bảng/công thức cần nêu riêng phải có vị trí cụ thể. Ghi ngày kiểm, phạm vi đã kiểm, phần chưa kiểm và kết luận `pass`/`fail`. Chỉ `pass` khi toàn bộ nội dung cần giữ đã được đối chiếu và không còn sai lệch chưa xử lý hay phần chưa xác minh; không ghi `pass` cho phần còn lại chỉ vì một số trang đã đúng.

### 2.2. Cổng B — bản giải thích phải đúng nội dung và ý nghĩa của nguồn (DEC-030)

Thực hiện thành một lượt kiểm chứng riêng sau khi viết xong bản giải thích, trước lint/build/giao bản mới. Đọc lại trực tiếp bản gốc đã chốt ở cổng A, đối chiếu với **toàn bộ** `<slug>.md`, cả lớp nền và lớp phân tích; không chỉ so với research hoặc bản Markdown trích xuất vì chúng có thể lặp cùng một lỗi.

1. **Mọi câu, không lấy mẫu:** tách từng câu thành các mệnh đề có thể kiểm chứng; một câu chứa nhiều ý phải kiểm đủ từng ý. Rà cả khối đầu trang, bullet, bảng, công thức, caption, alt text và chữ trong hình tự vẽ. Câu chuyển ý thuần tuý vẫn phải được đọc để bảo đảm không ngầm thêm nhận định.
2. **Mọi số liệu và công thức:** đối chiếu số, đơn vị, dấu/chỉ số, định nghĩa biến và giả định với đúng trang/bảng/ô của nguồn. Kiểm dataset, split, metric, cấu hình, baseline, một mô hình hay ensemble, điều kiện huấn luyện/đánh giá và chiều tốt/xấu của metric. Không ghép số của các thí nghiệm khác nhau; không đổi chênh lệch tương đối thành điểm phần trăm. Số tự tính/minh hoạ phải được nhận diện đúng, có đầu vào truy vết và phép tính đã chạy trong research, không trình bày như số paper báo cáo.
3. **Mọi diễn đạt, tư tưởng và cơ chế:** câu dịch/diễn giải phải bảo toàn chủ thể, phạm vi, phủ định, điều kiện và mức độ chắc chắn; công thức và lời giải thích phải cùng nghĩa. Không biến trực giác thành cơ chế tác giả đã chứng minh, tương quan thành nhân quả, quan sát thực nghiệm thành bảo đảm tổng quát, hoặc "có thể" thành "chắc chắn". Đơn giản hoá cho lớp nền không được làm sai cơ chế hay xoá điều kiện quan trọng.
4. **Đóng góp và ý nghĩa nghiên cứu:** đối chiếu hai chiều giữa các mục/kết luận chính của paper và bản giải thích để không bỏ sót hoặc đổi nghĩa vấn đề, ý tưởng cốt lõi, đóng góp, kết quả, giới hạn và thông điệp nghiên cứu. Kết luận/ablation phải đủ bằng chứng và điều kiện đi kèm; không suy từ một cấu hình thành mọi cấu hình. Nhận định về tính mới, "đầu tiên", ảnh hưởng lịch sử hay đánh giá của người viết phải có căn cứ đúng loại, không gán cho tác giả nếu paper không nói.
5. **Phân biệt nguồn với phần bổ sung:** giữ phân loại của `prompt.md` §2. `textbook` không cần verify nguồn ngoài nhưng phải đúng và không mâu thuẫn giả định của paper; `external-claim` phải có nguồn gốc đã `verified`; `hypothesis`/suy luận phải có căn cứ, đứng đúng lớp và giữ ngôn ngữ rào đón. Không buộc các phần bổ sung phải là phát biểu nguyên văn của paper, nhưng không được tráo chúng thành kết quả của paper. Paper không nói rõ thì ghi đúng sự không rõ ràng; lỗi gõ/mâu thuẫn của nguồn phải được xử lý minh bạch trong research, không âm thầm "chữa" ý nguồn.
6. **Sửa rồi đối chiếu lại:** nếu lỗi bắt nguồn từ extract thì quay lại cổng A; nếu research ghi sai thì sửa research theo bản gốc trước, rồi đồng bộ bản giải thích. Không chỉ sửa con số để qua L-07. Mệnh đề không có căn cứ phải được kiểm chứng hoặc bỏ; không che sai lệch bằng một câu rào đón. Còn sai lệch/chưa kiểm đủ thì `fail`: không lint/build/giao bản mới hay đánh dấu `completed`; nếu không thể giải quyết, ghi blocker theo §2.

Lưu bằng chứng ở mục **"Đối chiếu bản giải thích với nguồn"** trong `<slug>.research.md`:

| Vị trí câu/ô/hình trong bản giải thích | Mệnh đề hoặc số liệu | Loại tri thức | Vị trí trong bản gốc / căn cứ bổ sung | Kết quả và cách sửa |
| --- | --- | --- | --- | --- |

Mỗi mệnh đề nội dung phải có dòng đối chiếu; không thay toàn bộ bảng bằng một dòng "đã đọc, đúng". Lưu thêm ánh xạ các mục/đóng góp/kết luận của paper sang research và bản giải thích để kiểm độ bao phủ; chỉ dẫn thuần tuý có thể ghi chung theo vị trí đoạn, nhưng không được gộp bỏ các claim. Ghi ngày kiểm, SHA-256 bản gốc và bản giải thích, danh sách hình đã kiểm, phạm vi còn thiếu và kết luận `pass`/`fail`. Chỉ `pass` khi đã kiểm toàn bài, các số khớp đúng ngữ cảnh, các câu bảo toàn ý nguồn, phần bổ sung đúng loại và không còn sai lệch/chỗ chưa có căn cứ.

### 2.3. Hiệu lực của bằng chứng và giới hạn công cụ

- Thay bản gốc, phiên bản, `paper.md` hoặc hình trích xuất → kiểm lại cổng A và các nội dung Research/Editorial bị ảnh hưởng, rồi cổng B. Tạo lại Markdown không tự mang theo kết quả `pass` của lần trước.
- Sửa bản giải thích/hình sau cổng B, kể cả để sửa lint hoặc render → kiểm lại mọi mệnh đề bị ảnh hưởng, cập nhật bằng chứng và SHA-256 rồi mới build/giao bản mới; không xác định được đầy đủ ảnh hưởng thì chạy lại toàn cổng B.
- Hai cổng là kiểm chứng nội dung có đọc nguồn và lưu bằng chứng, **không phải kiểm tra tự động hiện có**. `paper_to_md.py`, `lint_guide.py` và `build_pdf.py` chưa tự xác minh ngữ nghĩa hay chặn theo bằng chứng hai cổng; agent phải tuân thủ thứ tự của §2. Converter thành công, L-07/L-08 sạch và lint 0 error không chứng minh bản giải thích trung thành với paper.
- Áp dụng từ lần extract/giải thích/chỉnh sửa tiếp theo, kể cả file có sẵn chưa có bằng chứng; không tự ghi nhận 134 bản extract hay các guide cũ đã qua hai cổng, không tự đổi status lịch sử trong `plan.md`. Đây là kiểm chứng trong cùng workflow, không phải mở một vòng viết paper mới.

### 2.4. Kiểm dạy lại trước cổng B (DEC-033)

Lượt kiểm biên tập bắt buộc, không phải một bản nháp khác hay luật linter. Áp dụng cho bản viết mới và bản được biên tập lại; không tự mở lại paper hay đổi trạng thái đã bàn giao.

1. **Đọc như người mới:** chỉ đọc khối đầu trang và toàn bộ lớp nền theo thứ tự in. Không tra bản gốc, research, bảng thuật ngữ hay lớp phân tích để bù chỗ thiếu. Kiểm cả caption và sơ đồ dùng để dẫn nhập.
2. **Kể lại bằng lời một đứa trẻ 5 tuổi có thể theo được:** với ý chính của cả paper và từng kỹ thuật cốt lõi, nêu thứ cần làm, vì sao cách cũ chưa đủ, và lần theo ví dụ từ đầu vào qua thao tác tới đầu ra. Không dựa vào tên kỹ thuật, ký hiệu hay chi tiết chỉ có ở lớp phân tích. Với các đoạn nền còn lại, kiểm câu sau có theo được từ câu trước không, và đoạn đó có giúp hiểu vấn đề, cơ chế hay kết quả đang bàn không.
3. **Rà thuật ngữ trên cả bản:** theo `prompt.md` §5, giữ một tên chính cho mỗi khái niệm; kiểm lần đầu có giải thích tại chỗ, không dồn tên mới, không đổi cách gọi giữa văn xuôi, bảng, caption, alt text và hình tự vẽ. Kiểm dấu mốc giữa hai lớp và câu nối từ ví dụ sang cơ chế.
4. **Sửa và ghi kết quả:** nếu mắc ở một bước, sửa đoạn đó rồi kể lại; nếu không giải thích được vì thiếu hiểu biết, quay lại Research. Ghi trong mục "Kiểm dạy lại" của `<slug>.research.md`: một lời kể ngắn cho ý chính, một lời kể cho từng kỹ thuật cốt lõi, chỗ phải sửa nếu có, và kết luận `pass`/`fail`. Chỉ chuyển sang cổng B khi đạt; không ghi là đã thử với độc giả thật nếu chỉ tự kiểm.

Sau khi đã đạt, nếu sửa cách dẫn nhập, ví dụ, thuật ngữ hoặc mạch lập luận, kiểm lại đoạn bị ảnh hưởng và nơi dùng chung ví dụ/thuật ngữ, cập nhật mục "Kiểm dạy lại", rồi đối chiếu nguồn theo §2.3. Lượt kiểm này không thay bằng chứng cổng A/B.

## 3. Naming và cấu trúc thư mục (DEC-003, DEC-013, DEC-018)

```text
papers/<NN-group>/<slug>/      # nguồn (sinh bởi script, không sửa tay); <NN-group> = section của papers.md (DEC-024)
  paper.pdf | paper.html       #   bản gốc (fetch_papers.py)
  paper.md                     #   bản Markdown để đọc (paper_to_md.py)
  figures/                     #   hình trích từ paper
results/<NN-group>/<slug>/     # sản phẩm; cùng <NN-group> với papers/ (vd 01-cnn-deeplearning)
  <slug>.research.md           # dữ liệu/suy luận/claim và bằng chứng hai cổng kiểm chứng (KHÔNG build PDF)
  <slug>.md                    #   tài liệu duy nhất của paper (nguồn của <slug>.pdf)
  <slug>.pdf                   #   build_pdf.py
  (5 paper của lô DEC-022 còn <slug>-merge-report.md và _sources/ của quy trình hai nháp rồi gộp cũ; paper mới không có)
  lint-report.md               #   lint_guide.py (kèm lý do chấp nhận warn)
  figures/                     #   hình được nhúng trong tài liệu
```

> AlexNet là paper đầu tiên theo layout này (DEC-018) và đầu tiên gộp thành một tài liệu (DEC-021). Từ DEC-023, bản giải thích được viết thẳng thành một tài liệu, không tạo hai nháp hoặc chạy `merge_check.py`, nhưng giữ hai lớp: vấn đề cơ bản trước, phân tích sâu sau trong từng mục. Tên file không dùng `guide.md` để khỏi nhầm với runbook này.
> **Bản giao cuối (DEC-022, DEC-030, DEC-032, DEC-033):** chỉ giao khi đạt lượt kiểm dạy lại, cổng A/B còn hiệu lực, lint 0 error và đã xem PDF. Chép `results/<NN-group>/<slug>/<slug>.pdf` vào `final_result/paper_explain/<NN-group>/<n>-<Tên>.pdf` và `papers/<NN-group>/<slug>/paper.pdf` vào `final_result/paper_original/<NN-group>/<n>-<Tên>.pdf`. Dùng cùng tên và số; dựng lại PDF thì làm mới bản giải thích sau khi kiểm lại các điều kiện này.
>
> **Thứ tự giao:** đánh số `1-`, `2-`, … từ đầu trong mỗi nhóm, theo năm xuất bản tăng dần. Ưu tiên năm của kỷ yếu hoặc tạp chí chính thức đầu tiên; nếu không có, dùng năm công bố công khai đầu tiên, không dùng năm cập nhật. Cùng năm thì giữ thứ tự ID trong `plan.md`. Khi giao thêm paper vào giữa, đánh lại số ở cả hai thư mục và cập nhật các đường dẫn đang dùng. Giữ nguyên slug và thứ tự xử lý backlog.

- Slug đã được gán sẵn trong cột **Output slug** của `plan.md` — dùng đúng slug đó cho cả `papers/` và `results/`. Thư mục nhóm `<NN-group>` lấy theo section của ID đầu tiên của slug (bảng `SECTION_DIRS` ở `scripts/fetch_papers.py`: `01-cnn-deeplearning`, `02-object-detection-segmentation`, `03-attention-transformer-nlp`, `04-optimization-transformer-blocks`, `05-vit-self-supervised-vision`, `06-generative-ai`, `07-scaling-foundation-llm`, `08-llm-training-alignment-adaptation`, `09-vision-language-multimodal`, `10-retrieval-augmented-agents`, `11-ai-systems-efficient-training`, `12-scientific-ai`, `13-deepseek-llm-code`, `14-deepseek-vision-multimodal`, `15-deepseek-moe-efficient-llm`, `16-deepseek-infra-training-systems`, `17-deepseek-frontier-architecture`, `18-efficient-sequence-modeling`, `19-llm-open-weight-ecosystem`, `20-multimodal-foundation-models`); entry trùng (P7.5 = P18.2) nằm ở nhóm của ID đầu.
- Quy tắc sinh slug (cho entry mới): nếu title có tên ngắn trong ngoặc cuối `(...)` → dùng tên đó; ngược lại dùng phần trước dấu `:`; nếu không có `:` → toàn bộ title. Lowercase, ký tự không phải `a-z0-9` → `-`, gộp `-` liên tiếp. Ngoại lệ ghi tay: `P2.9` → `deeplabv3-plus`.
- Entry trùng paper (P7.5 = P18.2) → một folder chung `mamba/` (DEC-005).
- Hình trong bản publish: đặt tên mô tả (`architecture.png`), nhúng bằng đường dẫn tương đối `![…](figures/<file>)`.

## 4. Khung và định dạng file publish

Khung H1/H2 và hai lớp nằm ở `prompt.md` §4. L-09 kiểm danh sách H2; L-29 chỉ kiểm phần mở có dạng đoạn văn. Dấu mốc `Phân tích kỹ thuật.` là chữ đậm đầu đoạn, không phải heading. Định dạng để build PDF (đã kiểm chứng bằng `build_pdf.py` trên AlexNet):

- Code block (```` ``` ````) chỉ đặt ở **cấp ngoài cùng**, không thụt vào trong gạch đầu dòng, và chỉ cho code hoặc công thức nhiều dòng. Mỗi dòng ≤ ~78 ký tự.
- Mỗi hình có **dòng chú thích hiển thị** ngay dưới ảnh, viết thành một đoạn in nghiêng độc lập (`*…*`). Theo yêu cầu đọc độc lập (DEC-028), hình gốc ghi `*Hình từ bài báo gốc: …*`; hình tự vẽ ghi `*Hình tự vẽ từ <nội dung thí nghiệm/dữ liệu/kiến trúc>: …*`. Không ghi số hình của nguồn trong caption; vị trí nguồn giữ ở research file. Alt text không hiện khi in. Ảnh và chú thích phải liền nhau (renderer ghép hai khối). Hình tự vẽ bằng `pymupdf` hoặc `matplotlib`, lưu PNG ≥ 1.000 px chiều rộng nếu muốn rộng bằng khổ chữ.
- Đường dẫn hình tương đối `figures/<file>`. Hình SVG phải đổi sang PNG trước khi nhúng.
- Tài liệu không có link chéo sang file khác. URL ngoài viết dạng link text.
- Heading đánh số (`## 1. …`). Tiêu đề cột bảng ngắn: renderer không cho tiêu đề cột xuống dòng, tiêu đề quá dài bị cắt.
- Công thức viết bằng LaTeX: `$…$` trong câu, `$$…$$` riêng một dòng (không dùng code block). Renderer dùng matplotlib mathtext nên chỉ hỗ trợ tập con LaTeX: không có `\Big`, `\bigg`, `\left.` (dùng `\,/\,` hoặc viết lại biểu thức). Mỗi công thức có một câu ngay sau giải thích mọi ký hiệu.
- Không dùng `[1]`-kiểu trích dẫn số trong bản publish (L-02), và không có mục Tài liệu tham khảo (L-09). Công trình khác nêu trong câu, lần đầu theo dạng `Tên ngắn (Tác giả, năm)`; nguồn đầy đủ nằm ở research file.
- **Đọc độc lập (DEC-028):** thực hiện `prompt.md` §3 và §5: không dùng mã vị trí nguồn hay bản dịch đánh số tương đương trong publish; thay bằng nội dung tự đủ, giữ vị trí gốc trong research. Rà trước khi render, kể cả chữ trong hình tự vẽ; linter hiện chưa tự động kiểm tra quy tắc này. Tham chiếu nội bộ phải có đích rõ ràng trong chính bản explain.

## 5. Definition of Done + QA checklist (DEC-007, DEC-018, DEC-030, DEC-033)

Paper chỉ `completed` khi tất cả đúng:

- [ ] Nguồn đã được tải và đọc thực sự (không viết từ trí nhớ).
- [ ] Nguồn khớp paper trong `papers.md`, hoặc lệch đã được ghi và có decision xử lý.
- [ ] **Cổng A `pass`** (§2.1): toàn bộ bản trích xuất đã đối chiếu bản gốc; có bằng chứng, phạm vi, ngày kiểm, SHA-256 và xử lý sai lệch trong research; không còn phần chưa xác minh.
- [ ] `<slug>.research.md` có: phạm vi đọc, số liệu kèm vị trí, số tự tính, cơ chế cho mọi kỹ thuật cốt lõi (loại `textbook`, `hypothesis`, hoặc do paper nêu), bảng "Đăng ký claim ngoài paper" (mỗi claim `verified` có nguồn và vị trí).
- [ ] Mọi claim `unverified` đã bị chặn khỏi bản publish (linter L-08 = 0).
- [ ] Số liệu trích từ paper đã đối chiếu lại với bảng/text gốc; số tự tính được chạy bằng script (L-07: mọi số trong bản publish có trong research file).
- [ ] Các phần từng không đọc được đã có kết quả đối chiếu nguồn rõ ràng; chỉ ghi "chưa đọc được" trong research không đủ để qua cổng A/B hay đánh dấu hoàn thành.
- [ ] `<slug>.md` đúng template (L-09). Các mục cần lớp nền và từng kỹ thuật có đoạn dẫn nhập trước chi tiết (L-29); không bảng hay cấu hình chi tiết trong lớp nền, giữ giới hạn số ablation (L-21). Ít nhất 2 hình (L-19), công thức LaTeX (L-20), mỗi kỹ thuật có giải thích cơ chế; mỗi câu rào đứng cạnh đúng nhận định.
- [ ] **Kiểm dạy lại `pass`** (§2.4): phần dẫn nhập đứng riêng vẫn kể lại được ý chính và từng kỹ thuật; ví dụ theo được từ đầu vào tới đầu ra; thuật ngữ nhất quán và dấu mốc đặt đúng. Kết quả trong research ứng với bản đang giao.
- [ ] **Cổng B `pass`** (§2.2): đã đối chiếu từng mệnh đề, mọi số liệu và hình của bản giải thích với nguồn/căn cứ đúng loại; bao phủ đúng tư tưởng, đóng góp, giới hạn và ý nghĩa nghiên cứu. Bằng chứng ứng với bản nội dung hiện tại, không còn sai lệch hoặc phần chưa kiểm; lint không thay điều kiện này.
- [ ] `lint-report.md`: 0 `error`; mỗi `warn` còn lại có lý do chấp nhận.
- [ ] `<slug>.pdf` đã build, đã mở xem: nội dung giữ đúng bản Markdown đã qua cổng B; không mất/đổi số, dấu hoặc ý trong công thức/bảng/hình/câu văn; không bảng hay hình bị cắt qua trang mất header, không URL thô, không tiêu đề cột xuống dòng, không trang nào chủ yếu là chú thích nguồn.
- [ ] Mọi hình được nhúng có trong `../results/<NN-group>/<slug>/figures/`; có chú thích hiển thị bên dưới. Văn xuôi, caption và hình tự vẽ không còn mã vị trí nguồn; số hiệu nguồn được lưu trong research (DEC-028).

## 6. Cập nhật state sau khi xong 1 paper

| File | Cập nhật |
| --- | --- |
| `plan.md` | Status → `completed` (hoặc `blocked`), milestone nếu đóng section |
| `working.md` | Chuyển current paper sang paper kế tiếp; xoá việc dở đã xong |
| `results.md` | Thêm dòng vào index + insight đã xác nhận (chỉ FACT có nguồn) |
| `questions.md` | Đóng/cập nhật câu hỏi liên quan |
| `decisions.md` | Chỉ khi có quyết định mới |
| `changelog.md` | Một entry ngắn cho milestone |

## 7. Quy ước ghi state

- Nhãn thông tin: `FACT`, `HYPOTHESIS`, `DECISION`, `TODO`.
- Ngày theo format `YYYY-MM-DD`; chỉ ghi ngày thực tế đã xảy ra.
- ID: paper `P<section>.<index>`; decision `DEC-XXX`; question `Q-XXX`.

## 8. Tooling (DEC-009, DEC-010, DEC-012, DEC-018)

Chạy từ root `cv-legend/` (`uv run` tìm `pyproject.toml` + `uv.lock` theo thư mục hiện tại):

```bash
python3 scripts/fetch_papers.py --only P1.1,P1.2 [--arxiv-src] [--dry-run]  # tải bản gốc → papers/<NN-group>/<slug>/
uv run scripts/paper_to_md.py P1.1 P1.2 [--force] [--engine auto|html|pdf]   # → papers/<NN-group>/<slug>/paper.md + figures/
uv run scripts/paper_to_md.py --all                                          # mọi paper đã tải
uv run scripts/paper_pdf.py render <slug> 3 6 9                              # trang PDF → /tmp/papers/<slug>/pNN.png
uv run scripts/lint_guide.py <slug> [--round N]                              # → results/<NN-group>/<slug>/lint-report.md; exit 1 nếu có error
uv run scripts/build_pdf.py <slug>                                              # lint rồi build → results/<NN-group>/<slug>/<slug>.pdf (paper còn cặp cũ: <slug>-{overview,deep}.pdf)
uv run scripts/merge_check.py <slug>                                            # chỉ cho 5 paper DEC-022 (quy trình gộp cũ): đối chiếu bản gộp với _sources/ → <slug>-merge-report.md
```

- `paper_to_md.py` engine `auto`:
  - Paper arXiv → **html**: LaTeXML HTML của arXiv (`arxiv.org/html/<id>`, fallback `ar5iv`). Công thức giữ dạng LaTeX (`$…$`, `$$…$$ (n)`), bảng thành Markdown table, hình tải về và đặt tên theo caption: `figures/fig-NN.svg|png` (sub-figure: `fig-NN-2…`). Không có HTML → tự fallback **pdf** (header ghi lý do).
  - HTML (DEC-029): giữ ảnh cả trong ô bảng; lặp nội dung ô `rowspan` xuống từng hàng; tách bảng lồng thành bảng độc lập theo thứ tự panel. Escape dấu `|` trong nội dung ô (kể cả code), giữ toán trong ô trên một dòng. Footnote dùng `[^n]` và định nghĩa sau đoạn; code listing giữ nguyên thụt dòng. Lớp chữ/toán phủ ảnh SVG được bỏ, ảnh gốc vẫn giữ.
  - `paper.html` (vd The Bitter Lesson) → **html** từ file local.
  - Còn lại → **pdf** (pymupdf4llm layout): marker `<!-- page N -->` mỗi trang. Mỗi figure/table dạng ảnh được cắt nguyên vùng từ trang theo caption "Fig./Figure/Table N" → `figures/fig-NN.png`, `table-NN.png`; ảnh lớn không caption → `p<NNN>-<k>.png`; ảnh nhỏ không caption (ảnh tác giả, logo) bị bỏ. Ảnh cỡ ký tự (công thức trong PDF cũ) → `⟦ký hiệu/công thức dạng ảnh — xem trang N⟧`.
  - Danh sách **References** bị cắt khỏi `paper.md` (trích dẫn `[n]` trong bài giữ nguyên; tra trong bản gốc khi cần, ví dụ đọc thẳng `paper.pdf`: số thứ tự tham chiếu trong text có thể không khớp công trình mà câu văn nhắc, xem research file của AlexNet). Với HTML LaTeXML, dừng ở ranh giới bibliography của nguồn để không xoá hình/bảng đứng sau mà chưa có heading; PDF vẫn dừng ở heading tiếp theo.
- `paper.md` có header sinh tự động (ID, nguồn, engine, ⚠ cảnh báo) + mục lục có số dòng. Đoạn văn dài được ngắt dòng theo câu (≤ ~600 ký tự/dòng) để đọc theo range không bị cắt cụt. Không sửa tay; muốn tạo lại → `--force` (xoá và tạo lại `figures/`).
- Errata văn bản cho hai engine, đã đối chiếu PDF, nằm trong `scripts/paper_errata.json`: mỗi entry có `find`, `replace`, số lần khớp `count`, trang PDF `page` và lý do `why`. Chỉ áp dụng khi số lần khớp chính xác; header ghi trang/lý do/số chỗ đã sửa, hoặc `Erratum không khớp` nếu nguồn đổi. Không thêm errata cho paper chưa đối chiếu PDF; không sửa tay `paper.md`.
- Errata có thể giữ vùng bảng PDF dưới dạng ảnh khi tách chữ làm mất ký hiệu hoặc lẫn cột (`pdf_table_crops`: slug, trang, vùng theo điểm PDF và chuỗi neo). Converter chỉ thay vùng văn bản liên tục khớp neo; cổng A vẫn phải kiểm ảnh, chú thích và đường viền. GPT-2 dùng cách này cho bảng Natural Questions và các ví dụ phụ lục.
- `pdf_figure_crops` ghi đè vùng cắt hình bị ghép hoặc thiếu: slug → trang → tên `fig-NN.png` → `rect` theo điểm PDF. Nếu converter không tự tìm được hình, `anchor` phải khớp đúng một lần trên trang để chèn ảnh trước caption. Dropout dùng vùng riêng cho hai đồ thị đứng cạnh văn xuôi trên cùng một trang.
- Nếu máy chủ HTML thiếu ảnh, `html_archive_images` chỉ lấy đúng mục ảnh từ `source.tar.gz` sẵn có khi SHA-256 và URL phiên bản khớp cấu hình đã đối chiếu PDF. Tải kho nguồn bằng `fetch_papers.py --only <ID> --arxiv-src`; không lấy ảnh từ bản chưa chốt. GPT-3 dùng cách này cho 12 panel v4.
- Nếu ảnh HTML bị cắt mất nhãn hoặc sai bố cục, `html_pdf_figure_crops` thay đúng một tham chiếu hình bằng PNG cắt từ `paper.pdf` đã chốt SHA-256. Khai báo tên ảnh HTML, trang, `rect` theo điểm PDF, `dpi` và lý do; hình/caption xuất ra vẫn phải qua cổng A. ConvNeXt dùng cơ chế này cho đồ thị lộ trình thiết kế.
- Với nhóm panel LaTeXML bị tách, `html_pdf_figure_crops` cũng nhận `element_id` và `alt` để thay toàn bộ khối HTML bằng ảnh PDF, giữ caption và không tải lại các panel. `continuations` ánh xạ tên PNG tiếp theo tới `page`, `rect`, `dpi`, `alt` và `why`; converter giữ thứ tự khai báo trước một caption chung. Transformer-XL dùng cách này cho bảng kéo qua hai trang. `html_duplicate_appendix` xác định phần tích hợp cần giữ, bản độc lập trùng cần bỏ và danh mục chính. Converter ghép các mục danh mục qua tiêu đề duy nhất trước khi bỏ bản trùng; DINO dùng errata này cùng ảnh cắt PDF. Khi đối chiếu lại, kiểm cả số trích dẫn lẫn hình/bảng của phụ lục.
- Khi HTML của phiên bản chính chỉ bọc PDF, chỉ dùng HTML phiên bản lân cận nếu đã xác minh mọi khác biệt với PDF chính và phục hồi chúng bằng errata. `arxiv_id` nằm cùng cấu hình `html_pdf_figure_crops` chốt SHA-256 của PDF; với Adam, HTML v8 là đầu vào trích xuất, còn PDF v9 quyết định nội dung cuối.
- Converter cảnh báo ảnh đã tải nhưng không được nhúng, hàng bảng lệch số ô và tham chiếu tới khối gộp nhiều hình/bảng. Cảnh báo tham chiếu mơ hồ vẫn giữ dù đã có errata cho một số câu: Research phải đối chiếu PDF, không suy mọi tham chiếu đã đúng từ việc không có lỗi converter. Danh sách corpus cần chú ý ở Evidence DEC-029.
- Engine pdf với layout 2 cột: thứ tự đoạn quanh chỗ sang trang/sang cột đôi khi lệch (P1.1 trang 40: heading XI đứng trước Sec X-D). Thấy mạch văn bị đứt → xem trang render.
- Dependency khoá version trong `pyproject.toml` + `uv.lock` (DEC-014); `uv run` tạo `.venv/` ở root theo lock. Paper arXiv: mỗi request cách nhau ít nhất 3 s (cả hình); thời gian phụ thuộc số ảnh và mạng.
- `papers/manifest.json`: status tải, sha256 của bản gốc. Entry trùng (P7.5 = P18.2) dùng chung 1 folder.
- **Bài học từ P1.1:** text lấy từ PDF **mất ký hiệu toán** (biến, ×, dấu âm, chỉ số) → mọi số liệu/công thức trích dẫn phải đối chiếu trang render; `paper.pdf` luôn là bản gốc có thẩm quyền. Số đọc từ đồ thị ghi "xấp xỉ".
- **Bài học từ P1.5 (engine html):** công thức LaTeX đúng nhưng **số tham chiếu bảng/hình trong câu văn có thể sai** (ví dụ "In Table 5 …" thay cho Table 4; "Table 8 and 8"); luôn lấy số bảng theo **chú thích bảng** và đối chiếu trang PDF cho các bảng được trích dẫn. Hình `.svg` phải đổi sang `.png` trước khi nhúng nếu muốn convert PDF (`pymupdf.open(svg).convert_to_pdf()` → `get_pixmap(dpi=220)`). Tự tính lại FLOPs/số tham số từ bảng kiến trúc là cách kiểm chứng tốt cho paper về kiến trúc.
- **Bài học từ P1.2 (cổng kiểm chứng):** đọc toàn văn nguồn gốc bằng script (tải PDF, tìm từ khoá, in ngữ cảnh) nhanh hơn và an toàn hơn trích dẫn theo trí nhớ. Ví dụ AlexNet: kiểm chứng cho thấy bài One weird trick liệt kê conv4 có 384 filter, khác `torchvision.models.alexnet` (256), và AlexNet dẫn nhầm số tham chiếu cho CNN dạng cột của Cireşan et al.
- `build_pdf.py`: font Noto Serif/Sans/Sans Mono (OFL) đặt ở `scripts/fonts/`; layout từng khối bằng `pymupdf.Story`. Hình không bị cắt qua trang; bảng không vừa chỗ còn lại tách theo hàng và lặp header (tối thiểu 3 hàng mỗi phần, không để một hàng lẻ ở trang cuối), hoặc chuyển nguyên sang trang sau khi chỗ còn lại dưới 25% trang. Story không báo tràn khi ảnh cao hơn chỗ còn lại; script tự kiểm tra bằng `filled.y1`. Công thức dựng bằng matplotlib mathtext thành PNG (inline căn theo baseline qua `vertical-align`). Không xử lý dòng mồ côi (widow/orphan) ở đầu trang.
- **Bài học từ patch 02 (DEC-019):** (1) template Overview "bằng chứng chính cho mỗi thành phần" làm editor đổ hết số ablation vào Overview; giới hạn 2 số ablation (L-21). (2) Editor hiểu "không thêm thông tin mới" thành "không giải thích cơ chế"; research stage phải tự sinh cơ chế loại `textbook` hoặc `hypothesis` cho mọi kỹ thuật cốt lõi. (3) Kiến thức giáo khoa không cần cổng kiểm chứng; chỉ claim về công trình khác mới cần. (4) Bản dài chưa chắc sâu: đo bằng tỉ lệ trùng giữa hai bản (L-23) và tỉ lệ từ dành cho cơ chế, tổng hợp, phản biện.
- Nguồn ngoài đã đọc và nơi lưu: bảng "Đăng ký claim ngoài paper" trong `<slug>.research.md`. Bản publish không ghi trạng thái đối chiếu.
- **Bài học từ lô P1.1, P1.3, P1.4, P1.5 (DEC-022):** (1) renderer chỉ nhận công thức `$$ … $$` trên một dòng và mathtext không hỗ trợ `\tfrac`, `\Bigl`, `\sqrt3`, `\frac1P`; viết lại theo AGENTS. (2) Hình gốc trùng ở hai bản nháp (ví dụ Fig 2 của LeNet-5) khiến mục kiểm kê hình không khớp; bỏ lần xuất hiện trong deep trước khi gộp. (3) Paper không có hình (VGG) cần hình tự vẽ từ số tính lại; hình tính toán đọc từ nhãn in trên hình đồ thị của paper thì mô tả nội dung dữ liệu trong caption, lưu số hình nguồn ở research (DEC-028). (4) Số "tính lại" của chính paper (tham số, kết nối, phép tính) nên đối chiếu với số paper nêu: LeNet-5 khớp 60.000 tham số nhưng lệch C3 (156.000 so với 151.600); ResNet và VGG khớp torchvision. (5) `scout` kiểm chứng nguồn ngoài (arXiv, torchvision) nhanh và đủ cho cổng kiểm chứng; `task` không chạy được.
