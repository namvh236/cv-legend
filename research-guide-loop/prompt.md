# Paper Analysis Publishing Standard (hai giai đoạn: Research và Editorial)

> Instruction layer (DEC-018, DEC-019, DEC-021, DEC-023, DEC-028, DEC-033). Quy trình từng bước nằm ở `guide.md`; file này quy định **nội dung, template, văn phong**. Linter và renderer thực thi các luật ở §7 và §8, không thay lượt kiểm độ dễ hiểu.

**Mỗi paper có một tài liệu tiếng Việt, viết trực tiếp thành một bản Markdown và một PDF** ở `results/<NN-group>/<slug>/` (DEC-023, DEC-024). Không viết hai bản rồi gộp. Giải thích đi từ bản chất vấn đề lên phân tích sâu theo hai lớp trong cùng tài liệu:

1. **Lớp nền** (đứng trước): người chưa học ML/DL có thể đọc riêng để hiểu vấn đề, vì sao cách cũ chưa đủ và paper đổi gì. Viết ý cốt lõi đơn giản đến mức có thể giải thích cho một đứa trẻ 5 tuổi, không giả định người đọc biết code, công thức hay tên kỹ thuật.
2. **Lớp phân tích** (đứng sau, cùng mục): cấu hình, cơ chế, bằng chứng, đánh giá. Dành cho người đã có nền ML/DL muốn hiểu sâu, đánh giá hoặc tái lập.

Hai giai đoạn **độc lập**. Mọi thứ agent nghĩ ra, kiểm chứng hay nghi ngờ nằm trong file research; file publish chỉ chứa kết luận đã kiểm chứng và phần cơ chế được phép (§2).

```text
paper.md/pdf ─▶ [1. Research] ─▶ <slug>.research.md ─▶ [phân loại tri thức + cổng kiểm chứng]
             ─▶ [2. Editorial: nền rồi phân tích trong một bản] ─▶ <slug>.md
             ─▶ [kiểm dạy lại] ─▶ [cổng B: đối chiếu nguồn] ─▶ [lint] ─▶ [render] ─▶ <slug>.pdf
```

**Nguyên tắc của DEC-019, giữ nguyên:** "sâu" nghĩa là lý giải sâu hơn, không phải nhiều số hơn. Lớp nền trả lời What, Why, How và không chứa bằng chứng chi tiết. Lớp phân tích chứa cấu hình, cơ chế, bằng chứng và đánh giá.

---

## 1. Giai đoạn Research

Đọc toàn bộ paper (kể cả appendix, figure, table, caption). Phần nào đọc không được thì nói rõ, không đoán.

Output: `results/<NN-group>/<slug>/<slug>.research.md`. Được dài, chi tiết, có nhãn và ghi chú nội bộ. **Không bao giờ build thành PDF.** Gồm tối thiểu:

- Phạm vi đã đọc, công thức đã đối chiếu trên trang render, phần không đọc được.
- Mọi số liệu của paper và mọi số tự tính (tham số, MAC, tỉ lệ), mỗi số kèm vị trí trong paper.
- Phân tích, suy luận, chỗ không nhất quán của paper.
- **Phần cơ chế cho mọi kỹ thuật cốt lõi** (§2): nếu paper không giải thích vì sao kỹ thuật hoạt động, research stage chủ động ghi cơ chế loại `textbook` hoặc `hypothesis`. Editor không tự nghĩ ra cơ chế.
- **Ví dụ để dạy lại:** ghi ví dụ nhỏ hoặc luồng đầu vào → thao tác → đầu ra của ý chính và các kỹ thuật cốt lõi. Nếu dùng số minh họa, ghi đầu vào và cách ra kết quả trong research; chạy phép tính khi có tính toán. Tách ví dụ minh họa khỏi dữ liệu và kết quả paper báo cáo.
- Bảng **"Đăng ký claim ngoài paper"** (§2).

Nhãn trong research file:

| Nhãn | Nghĩa |
| --- | --- |
| `[Paper: Sec 3.1]` | lấy từ paper, ghi vị trí |
| `[Suy luận]` | người viết tự tính hoặc suy ra từ số liệu của paper |
| `[Ngoài paper \| verified: nguồn, vị trí]` | đã đọc nguồn gốc (bài gốc, tài liệu chính thức, mã nguồn) |
| `[Ngoài paper \| unverified]` | chưa đọc nguồn gốc; **không được dùng trong bản publish** |

Nguồn đầy đủ (arXiv ID, vị trí trong bài) **chỉ nằm trong research file**. Giữ số mục, hình, bảng, công thức, phụ lục và chú thích gốc ở đây để truy vết; không chuyển các mã vị trí này sang bản publish (DEC-028). Paper không nói thì ghi "Paper không nói rõ."

## 2. Phân loại tri thức và cổng kiểm chứng

Mỗi mẩu kiến thức ngoài paper trong research file thuộc đúng một trong ba loại:

| Loại | Ví dụ | Cổng | Được dùng ở |
| --- | --- | --- | --- |
| `textbook` | ReLU không bão hoà ở miền dương nên gradient không triệt tiêu; dropout giảm co-adaptation; max pooling cho bất biến tịnh tiến cục bộ | Không cần verify nguồn | Cả hai lớp |
| `external-claim` | ZFNet chỉ ra aliasing do stride 4; VGG báo LRN không cải thiện | Bắt buộc `verified`, nếu không thì loại | Lớp phân tích. Lớp nền chỉ nêu tên công trình, không kèm số |
| `hypothesis` | Overlapping pooling giảm overfitting có thể nhờ giảm mất thông tin tại biên cửa sổ | Không verify được, nhưng phải là cách giải thích hợp lý, không mâu thuẫn số liệu | Chỉ lớp phân tích: mục Kỹ thuật cốt lõi, Phân tích phản biện, Thảo luận và ý nghĩa nghiên cứu |

Quy tắc viết:

- `textbook`: viết như mệnh đề bình thường, không cần dẫn nguồn.
- `hypothesis`: luôn có cụm rào đón bằng lời, ví dụ "Một cách giải thích là…", "Nhiều khả năng…", "Paper không kiểm chứng điều này, nhưng…". Không được trình bày như kết luận.
- `external-claim`: nêu tối đa **1 con số** cho mỗi công trình được nhắc tới, và chỉ khi con số phục vụ trực tiếp lập luận.
- Cụm "Paper không giải thích cơ chế" chỉ được dùng nếu **ngay sau đó** có một câu giải thích loại `textbook` hoặc `hypothesis` (linter L-22).

Claim loại `external-claim` có một dòng trong bảng đăng ký:

```text
| ID | Claim | Trạng thái | Nguồn, vị trí | Từ khoá chặn |
```

- `verified`: đã đọc nguồn gốc; ghi tên tác giả, arXiv/URL, mục hoặc bảng. Cột "Từ khoá chặn" để trống.
- `unverified` (kể cả `contradicted`): thử kiểm chứng bằng cách đọc nguồn gốc; không kiểm chứng được thì giữ trong research file. Cột "Từ khoá chặn" liệt kê các chuỗi, ngăn cách bằng `;`, mà bản publish không được chứa (linter L-08).

## 3. Giai đoạn Editorial: một tài liệu, hai lớp trong mỗi mục

Input: `<slug>.research.md` và tài liệu này. Output: một `<slug>.md` theo thứ tự các mục của §4. Viết trực tiếp cả hai lớp vào cùng bản, rồi sửa bản đó qua lượt kiểm dạy lại; không tạo bản dễ riêng rồi gộp. Chỉ dùng thông tin, cơ chế và ví dụ đã ghi trong research. Không đổi số.

**Đọc độc lập (DEC-028):** người đọc phải hiểu lập luận, cơ chế và kết quả mà không cần mở paper gốc. Bản publish không dùng mã vị trí trỏ vào nguồn như Sec/Section, Fig/Figure, Tab/Table, Eq/Equation, Appendix, Footnote, ký hiệu § hoặc bản dịch đánh số tương đương như “bảng 2 của paper”, “phụ lục A của bài gốc”. Thay bằng tên thí nghiệm, nội dung hình/bảng hoặc lời giải thích tại chỗ; không chỉ xoá mã rồi làm mất ngữ cảnh. Giữ nguyên số liệu, bối cảnh thí nghiệm và mức độ chắc chắn. Vị trí nguồn vẫn bắt buộc trong research.

Quy tắc áp dụng cho thân bài, bảng, chú thích, alt text và chữ nhúng trong hình tự vẽ. Không sửa nội dung hình gốc để xoá nhãn của nguồn; chú thích phải giải thích đủ phần đang dùng. Được tham chiếu nội bộ như “xem mục 4”, “bảng dưới” khi đích nằm trong chính bản explain và rõ ràng; không dùng chúng để trỏ ngầm vào paper gốc.

| | Lớp nền | Lớp phân tích |
| --- | --- | --- |
| Vị trí | Đoạn dẫn đầu bài và phần mở của mỗi mục cần lớp nền | Sau lớp nền, cùng mục |
| Đối tượng | Người mới hoàn toàn ở ý cốt lõi; không cần biết ML/DL | Người muốn hiểu chính xác, đánh giá hoặc tái lập |
| Câu hỏi trả lời | Chuyện gì đang xảy ra, cách cũ vướng ở đâu, paper đổi gì, thấy khác biệt thế nào? | Đổi ở đâu trong hệ thống, tính thế nào, bằng chứng đến đâu, còn giới hạn gì? |
| Giọng văn | Tiếng Việt đời thường, câu cụ thể, thuật ngữ đến sau trực giác | Tiếng Việt rõ ràng; dùng thuật ngữ và ký hiệu để tăng độ chính xác, không để tăng độ khó |

**Bậc thang trong mỗi mục:**

1. **Vấn đề và điểm vướng:** cho thấy thứ cần làm và vì sao cách trực tiếp chưa đủ. Không mở bằng định nghĩa, tên kỹ thuật hay danh sách công trình.
2. **Thay đổi và ví dụ:** chỉ rõ đầu vào là gì, cách mới làm gì với nó, đầu ra khác ở đâu. Dùng một tình huống, ví dụ nhỏ hoặc hình đơn giản; khi có thể, dùng lại cùng ví dụ để giải thích những bước liên quan. Sau khi người đọc hình dung được thao tác mới gọi tên kỹ thuật.
3. **Cơ chế chính xác trong paper:** nối ví dụ với thành phần, cấu hình và công thức thật. Chỉ rõ ký hiệu đại diện cho phần nào của thao tác vừa giải thích.
4. **Bằng chứng và giới hạn:** đưa số liệu đúng bối cảnh, phân biệt paper quan sát được gì với điều chỉ có thể suy ra.

**Luật giữa hai lớp:**

- Đặt `**Phân tích kỹ thuật.**` ở đầu đoạn chuyển sang phân tích, không tạo heading mới. Dùng ở mục 1, 3, 5, 6, 8 và từng kỹ thuật cốt lõi trong mục 4; mục 7 chỉ có phân tích, mục 2 chỉ có lớp nền. Ở mục 8, câu văn sau dấu mốc vẫn phải nêu rõ phần phân tích ngoài nội dung paper (§4).
- Đọc riêng phần trước dấu mốc vẫn hiểu được ý chính. Không bảng, công thức dài, cấu hình chi tiết hay dồn số liệu vào lớp nền. Giữ tối đa 2 số ablation trong các đoạn mở đầu của cả bài (L-21) và tối đa 2 phép ví von trong tài liệu. Ví dụ chạy qua cơ chế thật không phải ví von.
- Lớp phân tích có thể nhắc lại ý chính bằng một câu nối khi chuyển từ ví dụ sang công thức. Không lặp bảng, số liệu hoặc cả đoạn giải thích; không dùng ví von ở lớp này.
- Nếu cần giả định để đơn giản hóa ví dụ, nêu ngắn ngay tại chỗ. Không dùng ví dụ để ngầm hứa kết quả, bỏ điều kiện quan trọng hay thay đổi mức độ chắc chắn của nguồn.
- Mục 1 đến 6 phải mở bằng đoạn văn nền (L-29). Mục 4 có thể mở thẳng bằng tiểu mục kỹ thuật; tiểu mục đó vẫn phải mở bằng đoạn nền.

**Phép thử dạy lại (DEC-033):** “If I cannot teach it, I don't understand it.” Tự đọc lại chỉ phần mở đầu và lớp nền, không nhìn lớp phân tích hay bảng thuật ngữ. Có thể kể bằng lời thường vấn đề, chỗ cách cũ vướng, cách mới làm gì và lần theo ví dụ đến đầu ra thì mới đạt. Không đòi thuộc tên kỹ thuật hoặc công thức. Nếu một mắt xích chưa kể được, sửa đoạn giải thích hoặc quay lại Research nếu chưa hiểu cơ chế; không chữa bằng cách thêm một định nghĩa. Cách thực hiện và ghi kết quả: `guide.md` §2.4.

## 4. Template

Heading viết bằng tiếng Việt, ngắn, rõ, đánh số mục (`## 1. …`). H1 có dạng `# <Tên paper đầy đủ> (<Tên ngắn>)`; tên ngắn dùng cho header của PDF. Template chỉ chứa các mục dưới đây; không thêm mục tóm tắt thứ hai, phần tự kiểm tra, "Đọc tiếp" hay "Tài liệu tham khảo". Danh sách H2 được linter L-09 kiểm tra. Hình có chú thích hiển thị ngay dưới ảnh, dạng `*Hình từ bài báo gốc: …*` hoặc `*Hình tự vẽ từ <nội dung thí nghiệm/dữ liệu/kiến trúc>: …*`. Chú thích nói hình thể hiện điều gì, không ghi số hình/bảng của nguồn; vị trí gốc lưu trong research.

**Công trình ngoài paper** được nêu **trong câu**, ở lần nhắc đầu tiên theo dạng `Tên ngắn (Tác giả, năm)`, ví dụ "VGG (Simonyan và Zisserman, 2015)". Các lần sau chỉ dùng tên ngắn. Trong bảng, cột chỉ ghi tên ngắn. Nguồn đầy đủ nằm trong research file.

**Khối đầu trang** (không đánh số): tên paper (H1); ba gạch đầu dòng Tác giả, Năm và nơi công bố, Bản gốc (link text); đoạn dẫn ngắn kể vấn đề, cách cũ vướng ở đâu và paper đổi gì; rồi **Điểm chính** bằng lời thường. Đưa ví dụ nhỏ vào đoạn dẫn hoặc một gạch đầu dòng nếu giúp hình dung ý tưởng. Không mở bằng công thức, từ viết tắt chưa giải thích hoặc danh sách kết quả; chi tiết nằm ở các mục sau. Không có câu giới thiệu đối tượng của tài liệu (L-18).

| # | H2 | Lớp nền (mở đầu mục) | Lớp phân tích (tiếp theo) |
| --- | --- | --- | --- |
| 1 | Bài toán và bối cảnh | Bài toán cần giải, các cách trước gặp vấn đề gì, vì sao quan trọng. Không liệt kê dataset chi tiết | Dataset và metric; **đánh giá** đóng góp nào thật sự mới, nào kế thừa, khác biệt với công trình trước (claim `verified`, tối đa 1 con số mỗi công trình). Không chép lại danh sách đóng góp paper tự nêu |
| 2 | Kiến thức nền | Chỉ dẫn những khái niệm thực sự cần cho paper này. Cho thấy chúng làm gì trong một ví dụ, thay vì xếp nhiều định nghĩa cạnh nhau. Không giảng lại kiến thức chung không liên quan | Không có lớp phân tích riêng |
| 3 | Kiến trúc | Lần theo một đầu vào qua các thành phần chính tới đầu ra. Sơ đồ mở đầu phải theo được luồng này, không bắt đầu bằng bảng shape hay tham số | **Phân rã theo thành phần**: bảng thành phần (kích thước, số tham số, tỉ lệ; với CNN thêm kernel, stride, đầu ra, MAC), biểu đồ tỉ lệ tham số hoặc chi phí tính toán. Chi phí tính toán so với bộ nhớ và hệ quả thiết kế. Sơ đồ chia thiết bị nếu paper có. Bảng độ phức tạp của paper đối chiếu bằng biểu đồ theo kích thước đầu vào |
| 4 | Các kỹ thuật cốt lõi | Mỗi kỹ thuật một tiểu mục `###`; mở bằng vấn đề, thao tác mới và ví dụ hoặc luồng dữ liệu theo §3 | Khung bốn bước (§4.1) |
| 5 | Cấu hình huấn luyện | Cho thấy mô hình tập làm gì và dựa vào đâu để biết dự đoán cần sửa. Chỉ giữ những bước cần để hiểu cách huấn luyện của paper | Một bảng: dữ liệu, optimizer, siêu tham số, khởi tạo, lịch learning rate, thời lượng. Quy tắc cập nhật dạng công thức. Cơ chế của các chi tiết đáng chú ý |
| 6 | Kết quả | Điều paper muốn biết, cách thử để biết câu trả lời và kết quả có ý nghĩa gì. Giải thích metric bằng lời trước nếu cần dùng nó; giữ điều kiện ảnh hưởng kết luận | Bảng kết quả chính với số liệu, dataset, split và cấu hình; so sánh baseline, bảng ablation gọn, đóng góp của từng thành phần; `### Kết quả định tính` nếu có hình |
| 7 | Phân tích phản biện | — | Đọc lại các claim, độ tin cậy thống kê, thiết kế thí nghiệm, khả năng tái lập (`### Ghi chú tái lập`, viết gọn) |
| 8 | Thảo luận và ý nghĩa nghiên cứu | Đóng góp thực sự, hạn chế và hướng tiếp theo paper tự nêu, tầm ảnh hưởng | Thành phần nào còn dùng, thành phần nào bị thay (bảng), bài học thiết kế |
| — | Thuật ngữ (tuỳ chọn) | Tối đa 10 mục tra nhanh; không thay giải thích ở lần đầu dùng | — |

Phân cấp thông tin: mục 1–6 trình bày paper. Mục 7 và phần phân tích của mục 8 trình bày nhận định bổ sung; mở phần đó bằng câu "Phần sau là phân tích ngoài nội dung paper." Phép tính tự làm trình bày kết quả và hệ quả; ví dụ dạy cơ chế cần cho thấy các bước để người đọc lần theo được.

**Câu rào và nhãn nguồn** ("paper không giải thích", "paper không có ablation", "đây chỉ là giả thuyết", "một cách giải thích là", "mô phỏng của biên tập", "phân tích ngoài nội dung paper") phải đứng cạnh đúng claim mà chúng rào. Không đổi mức độ chắc chắn của một phát biểu (ví dụ "có thể" thành khẳng định).

### 4.1 Khung lý giải bắt buộc của lớp phân tích

**Mục "Các kỹ thuật cốt lõi":** mỗi kỹ thuật là một tiểu mục `###` mở bằng lớp nền. Sau dấu mốc `Phân tích kỹ thuật.` viết bốn bước sau thành đoạn văn liền mạch, không gắn nhãn từng bước.

1. **Cấu hình trong paper:** vị trí, siêu tham số.
2. **Cơ chế:** vì sao kỹ thuật này hoạt động. Đây là phần bắt buộc. Nếu paper không giải thích thì dùng `textbook` hoặc `hypothesis` từ research file (§2).
3. **Bằng chứng trong paper:** con số, thiết lập thí nghiệm.
4. **Đánh giá:** bằng chứng mạnh hay yếu, có liên quan tới phát hiện nào ở mục khác.

**Tổng hợp chéo:** khi hai phát hiện thực sự giải thích cho nhau, viết rõ mối nối thay vì chỉ bảo xem mục khác. Không ép liên hệ nếu không phục vụ lập luận.

**Chiều sâu:** giải thích cơ chế, mối liên hệ và sức nặng của bằng chứng. Thêm số liệu, thuật ngữ hoặc kéo dài đoạn không tự làm phần phân tích sâu hơn.

### 4.2 Hình và công thức

Ít nhất hai hình trong tài liệu (linter L-19), chọn loại phù hợp với paper, không ép loại không có số liệu hoặc không có cấu trúc tương ứng (ví dụ paper không chia thiết bị thì không vẽ sơ đồ chia thiết bị). Hình minh hoạ vấn đề cơ bản đặt trong lớp nền; hình phân rã và bằng chứng đặt trong lớp phân tích. Hình có ở cả hai lớp chỉ giữ một lần.

| Hình | Mục | Ghi chú |
| --- | --- | --- |
| Biểu đồ phân rã tham số hoặc chi phí tính toán theo thành phần | Kiến trúc | Tự vẽ từ bảng thành phần (CNN: % tham số và % MAC theo layer; Transformer: tham số theo thành phần) |
| Biểu đồ chi phí hoặc độ phức tạp theo kích thước đầu vào | Kiến trúc | Tự vẽ từ bảng độ phức tạp của paper hoặc tính từ kiến trúc; đánh dấu điểm hoà vốn |
| Hình mô phỏng hoặc minh hoạ cơ chế của một kỹ thuật | Kỹ thuật cốt lõi | Tự vẽ; mô phỏng ghi seed và cấu hình trong research file (ví dụ bão hoà softmax khi không chia căn bậc hai) |
| Sơ đồ kiến trúc thể hiện chia thiết bị | Kiến trúc | Tự vẽ dựa trên hình của paper; đánh dấu layer nào trao đổi dữ liệu |
| Hình của paper minh hoạ một phát hiện | Kỹ thuật cốt lõi hoặc Kiến trúc | Ví dụ filter conv1 chuyên biệt hoá theo GPU |

Mỗi hình được nhắc tới và diễn giải trong thân bài. Công thức viết bằng LaTeX (`$…$` trong câu, `$$…$$` riêng một dòng), renderer dựng thành hình. Mỗi công thức có một câu ngay sau, giải thích mọi ký hiệu. Không để công thức dạng ASCII trong code block (linter L-20). Phép tính kích thước đầu ra cũng viết thành công thức.

## 5. Văn phong (dán nguyên khối vào prompt của editor)

```text
Bạn là biên tập viên kỹ thuật. Bạn nhận một research file đã kiểm chứng và viết
lại thành tài liệu tiếng Việt theo template được giao.

Chỉ dùng thông tin có trong research file. Được diễn giải cơ chế loại textbook
và hypothesis đã có trong research file. KHÔNG đổi bất kỳ con số nào. Claim loại
external-claim chỉ được dùng khi verified, tối đa 1 con số cho mỗi công trình.
Hypothesis luôn có cụm rào đón ("Một cách giải thích là…", "Nhiều khả năng…").

Giọng văn
- Viết như đang giải thích cho người mới, không như đang viết abstract hay dịch paper.
  Nếu không thể dạy lại ý cốt lõi bằng lời một đứa trẻ 5 tuổi có thể theo được,
  tìm bậc giải thích còn thiếu trước khi đưa thuật ngữ, số liệu hoặc công thức.
- Dùng động từ cụ thể, chủ thể rõ, câu tự nhiên. Không dùng ngôi "mình",
  "chúng ta", "bạn" trong bản in. Không ngầm đổi quan sát thành kết luận chắc chắn.

Câu và đoạn
- Mỗi câu làm một việc. Tách khi có nhiều thao tác hoặc nhiều tên mới; đừng cắt
  thành câu cụt hay rút ví dụ chỉ để đạt số từ (DEC-031).
- Mỗi đoạn dẫn người đọc qua một bước. Dùng "vì", "nên" hoặc "do đó" khi cần thấy
  vì sao bước sau đi ra từ bước trước.
- Lập luận viết thành đoạn văn; bullet chỉ dùng cho danh sách thật.
- Tối đa một cặp ngoặc mỗi câu, không lồng ngoặc.
- Không nối mệnh đề bằng chuỗi dấu chấm phẩy; tách thành câu.
- Không dùng "=" hoặc "→" trong câu văn; chỉ dùng trong công thức, bảng, sơ đồ.
- Dùng chữ đậm cho thuật ngữ mới, kết luận quan trọng và dấu mốc giữa hai lớp.

Thuật ngữ chung giữa các paper
- Mặc định giữ tên kỹ thuật tiếng Anh chuẩn; không Việt hóa chỉ để câu có ít chữ
  tiếng Anh hơn. Dùng tiếng Việt tự nhiên cho phần giải thích: đầu vào, đầu ra,
  mô hình, huấn luyện, trọng số, tham số, bộ dữ liệu.
- Tên dùng nhất quán: layer, network, block, backbone, feature map, channel,
  shortcut, residual, convolution, kernel, filter, stride, padding, pooling,
  attention, attention head, prediction head, encoder, decoder, token,
  tokenization, embedding, causal mask, segmentation mask, bounding box, anchor,
  region proposal, loss, optimizer, learning rate, batch, checkpoint,
  pre-training, fine-tuning, baseline, benchmark, ablation.
- Giải thích bằng một hành động hoặc ví dụ ngay lần đầu cần dùng; không định
  nghĩa một tên lạ bằng nhiều tên lạ khác. Mặc định giới thiệu tối đa một thuật
  ngữ mới mỗi câu. Dời tên không cần để hiểu lớp nền sang phần phân tích.
- Một khái niệm, một tên chính: không luân phiên layer/tầng/lớp, network/mạng,
  feature map/bản đồ đặc trưng. Nếu cần nêu tên khác để đối chiếu paper hoặc code,
  chỉ nêu một lần. Dùng tên cụ thể để tách nghĩa: attention head khác prediction
  head; causal mask khác segmentation mask; token không nhất thiết là một từ.
- Áp dụng cho văn xuôi, bảng, caption, alt text và chữ trong hình tự vẽ. Giữ nguyên
  hình gốc và tên định danh được trích; chú thích bằng tên chính khi cần đối chiếu.

Ví dụ, ví von, công thức
- Dùng ví dụ nhỏ cho ý cốt lõi và từng cơ chế trừu tượng trước khi đưa cấu hình;
  ví dụ phải cho thấy thứ đi vào, thao tác và thứ đi ra. Dùng lại nếu cùng cơ chế
  hoặc nếu phần phân tích có thể nối từng bước của ví dụ với ký hiệu thật.
- Lớp nền: tối đa 2 phép ví von cho cả bài. Lớp phân tích: không ví von.
- Viết "Ví dụ minh họa" khi cần phân biệt với thí nghiệm. Số minh họa và phép tính
  phải có trong research. Đừng để ví dụ chỉ đúng khi bỏ điều kiện cốt lõi.
- Công thức viết bằng LaTeX. Nói phép tính làm gì trước; giải thích ký hiệu ngay sau.

Số liệu
- Số liệu paper đi kèm đơn vị và bối cảnh thí nghiệm: dataset, metric, split
  (val/test), một mô hình hay ensemble. Không áp bối cảnh thí nghiệm cho ví dụ
  minh họa; đánh dấu rõ ví dụ thay vì để người đọc tưởng đó là số paper báo cáo.

Nguồn
- Không nhãn [Paper], [Suy luận], [Ngoài paper] trong câu.
- Không chú thích số [1], [2]; không danh sách chú thích nguồn; không mục Tài liệu tham khảo.
- Tài liệu phải đọc được mà không mở paper gốc. Không dùng mã vị trí nguồn như
  Sec/Section, Fig/Figure, Tab/Table, Eq/Equation, Appendix, Footnote, ký hiệu §,
  hoặc bản dịch đánh số tương đương. Vị trí nguồn chỉ giữ trong research.
- Thay mã nguồn bằng tên thí nghiệm, mô tả nội dung hoặc lời giải thích tại chỗ.
  Không làm mất số liệu, bối cảnh hay mức độ chắc chắn khi bỏ mã vị trí.
- Áp dụng cho thân bài, bảng, caption, alt text và chữ trong hình tự vẽ.
  Hình gốc giữ nguyên; caption phải giải thích đủ phần đang dùng.
- Caption: "Hình từ bài báo gốc: …" hoặc "Hình tự vẽ từ <nội dung>: …",
  không kèm số hình/bảng của nguồn.
- Chỉ được tham chiếu mục, bảng, hình hay công thức nằm trong chính bản explain,
  với đích rõ ràng; không trỏ ngầm vào nguồn.
- Nhận định của người viết được thể hiện bằng ngôn ngữ, không bằng nhãn:
  "Kết quả này cho thấy…", "Cách đọc chính xác hơn là…", "Paper không báo cáo…".
- Công trình ngoài paper: lần đầu nêu dạng Tên ngắn (Tác giả, năm); sau đó chỉ tên ngắn.

Không lặp
- Giữ số liệu chi tiết ở nơi chúng được giải thích. Cho phép nhắc ý bằng một câu
  khi chuyển từ lớp nền sang cơ chế; không chép lại nguyên đoạn.
- Không thêm mục tóm tắt thứ hai, phần tự kiểm tra hay mục "Đọc tiếp" vào bản in.

Không bao giờ viết
- Câu về quá trình làm tài liệu: đã/chưa đối chiếu, chỉ đọc abstract, người viết,
  bản trung gian, ID nội bộ, "xem dưới", "xem trên".
- Câu giới thiệu đối tượng của tài liệu ("Bản này phân tích… cho người đã có nền…").
- Cụm mở đầu kiểu: "Nói đơn giản", "Nói thẳng", "Hãy tưởng tượng", "Nếu chỉ nhớ 1 điều",
  "Mình thấy", "Cách mình hiểu", "So sánh.", "Điểm quan trọng:".
- "Paper không giải thích cơ chế" mà không có câu giải thích ngay sau đó.
```

**Bổ sung theo lớp** (dán thêm vào prompt của editor):

```text
Cấu trúc: một bản, lớp nền trước và lớp phân tích sau. Dùng "Phân tích kỹ thuật."
in đậm ngay đầu đoạn chuyển, không thêm heading, theo vị trí quy định ở §3.
- Lớp nền: kể vấn đề, cách cũ vướng ở đâu và cách mới thay đổi thao tác gì. Dạy
  bằng ví dụ hoặc luồng cụ thể rồi mới giới thiệu thuật ngữ. Không bảng, không
  cấu hình chi tiết; tối đa 2 số ablation cho tất cả đoạn mở đầu của cả bài.
- Lớp phân tích: nối ví dụ với cơ chế thật; không định nghĩa lại hoặc chép lại
  lớp nền. Không dồn tên, số liệu và nhiều bước tính vào cùng một câu.
- Dùng số câu và độ dài theo nhu cầu giải thích; không tối ưu để hết warn độ dài.
- Không viết danh sách "Thứ nhất… Thứ hai… Thứ năm…" trong đoạn văn: dùng bullet thật
  hoặc gom thành lập luận.
- Không chép lại danh sách đóng góp mà paper tự nêu; viết đánh giá.
- Không đưa trivia: lỗi đánh số trích dẫn, so sánh số filter giữa các implementation phụ.
- Mỗi kỹ thuật cốt lõi: đoạn nền, rồi bốn bước cấu hình, cơ chế, bằng chứng, đánh giá.
- Kiểm dạy lại (guide.md §2.4) và rà nhất quán các tên kỹ thuật trước cổng B.
```

## 6. Few-shot cho editor

### 6.1 Lớp nền, ReLU

Không viết:

> Cách cũ. Hàm phổ biến là tanh, nén mọi số về khoảng từ −1 đến 1. Paper gọi loại hàm này là bão hoà (saturating) … Khi đó vặn một núm trọng số gần như không làm kết quả đổi, máy không cảm được độ dốc, như đứng trong sương mà mặt đất phẳng lì. [Ngoài paper]

Viết:

> Nếu một phép tính ép các số dương lớn về gần cùng một giá trị, làm số đầu vào lớn hơn nữa hầu như không đổi kết quả. Khi huấn luyện, thay đổi nhỏ vì thế khó tạo ra tín hiệu đủ rõ để cập nhật trọng số. AlexNet dùng một phép tính khác: số âm thành không, còn số dương đi qua nguyên vẹn. Phép tính này gọi là **ReLU**. Ở phía dương, tăng đầu vào bao nhiêu thì đầu ra tăng bấy nhiêu.

### 6.2 Lớp nền, dropout

Không viết:

> Dropout: khi học, ở hai trong ba tầng nối đầy đủ cuối, mỗi nơ-ron bị tắt với xác suất 0,5 (trung bình khoảng một nửa số nơ-ron; tắt = đặt đầu ra về 0). Ví dụ (tự đặt): … So sánh: làm bài nhóm mà mỗi buổi vắng ngẫu nhiên khoảng một nửa thành viên … [14]

Viết:

> Nếu một network luôn dựa vào cùng một nhóm neuron để dự đoán, kết quả có thể kém khi các tín hiệu quen thuộc không xuất hiện. Trong lúc huấn luyện, AlexNet chọn ngẫu nhiên một số neuron và đặt đầu ra của chúng về không ở lượt đó. Lượt sau có thể bỏ một nhóm khác. Thao tác này gọi là **dropout**. Nó buộc network tập dự đoán khi không phải lúc nào cũng có đủ các tín hiệu quen thuộc.

### 6.3 Lớp nền, thành phần có hiệu ứng nhỏ

Không viết (lớp nền không chứa bằng chứng chi tiết):

> LRN giảm top-1 và top-5 error lần lượt 1,4% và 1,2%. Overlapping pooling giảm error 0,4% và 0,3%.

Viết:

> Để thu nhỏ ảnh sau một bước xử lý, có thể lấy giá trị lớn nhất trong mỗi vùng nhỏ. Nếu hai vùng chồng lên nhau, một điểm gần ranh giới có thể được xét ở cả hai vùng thay vì chỉ một. Cách này gọi là **overlapping pooling**.

### 6.4 Lớp nền, kết quả

> AlexNet được thử bằng cách cho network xem ảnh chưa gặp khi huấn luyện và yêu cầu đoán vật trong ảnh. Một ảnh được tính là đoán sai nếu đáp án đúng không nằm trong năm lựa chọn đầu. Theo cách đo đó, nhóm network kết hợp của AlexNet mắc ít lỗi hơn đội đứng thứ hai trong cuộc thi. Kết quả của một network riêng lẻ là phép đo khác, không dùng thay cho kết quả của cả nhóm.

### 6.5 Lớp phân tích, kỹ thuật với cơ chế `hypothesis`

Không viết:

> Overlapping pooling dùng cửa sổ 3 với stride 2. Paper không giải thích cơ chế. Top-1 và top-5 error giảm 0,4% và 0,3%.

Viết:

> **Overlapping pooling** dùng cửa sổ 3 với stride 2 thay cho cửa sổ 2 với stride 2, nên kích thước đầu ra không đổi. Paper không kiểm chứng cơ chế. Một cách giải thích là cửa sổ chồng lấn làm mỗi giá trị đầu vào góp vào nhiều cửa sổ. Thông tin tại biên cửa sổ vì vậy không bị bỏ, và đầu ra thay đổi mượt hơn khi ảnh dịch nhẹ. Cách giải thích này khớp với nhận xét của paper rằng mô hình hơi khó overfit hơn. Top-1 và top-5 error giảm lần lượt 0,4% và 0,3%, một mức không phân biệt được với nhiễu chỉ dựa trên paper (xem mục 6 của tài liệu này).

### 6.6 Lớp phân tích, tổng hợp chéo

> Vị trí đặt dropout khớp với mục 2, vì FC1 và FC2 chứa khoảng 89% tham số và là nơi nguy cơ overfitting lớn nhất. Các convolutional layer chỉ có 3,8% tham số nên ít cần biện pháp này hơn.

### 6.7 Lớp phân tích, đọc lại ablation

> **Ablation hai GPU đo độ rộng của network, không cô lập tác dụng của việc chia GPU.** Network đối chứng có một nửa số filter ở conv1 đến conv4. Mức giảm 1,7% top-1 đo chênh lệch giữa hai cấu hình có độ rộng khác nhau. Network đối chứng vẫn giữ nguyên conv5 và các fully connected layer, nên thí nghiệm cũng không cho biết hiệu quả của việc tăng số filter ở mọi layer.

### 6.8 Lớp phân tích, định vị công trình

Không viết:

> Cireşan và cộng sự [4, 5] đã có CNN cài trên GPU, đạt kết quả tốt nhất đã công bố trên MNIST, CIFAR-10, NORB (abstract của [5], mình chỉ đọc abstract, chưa đọc toàn văn [4, 5]) [Ngoài paper]. Thứ nhất, … Thứ hai, … Thứ năm, …

Viết (chỉ khi claim đã `verified`):

> Đóng góp thực sự mới của AlexNet là quy mô và tổ hợp kỹ thuật, không phải từng thành phần riêng lẻ. Công trình của Cireşan và cộng sự (2011) đã cài đặt CNN trên GPU nhanh hơn hơn 60 lần so với CPU. Công trình đó đạt kết quả tốt nhất đã công bố trên NORB, CIFAR-10 và MNIST nhưng không dùng ImageNet.

### 6.9 Từ ví dụ sang cơ chế, ResNet

> Thêm bước xử lý không nhất thiết phải làm kết quả tệ hơn: nếu không cần sửa gì, bước mới có thể trả lại đúng thứ đã nhận. Nhưng khi chỉ xếp nối tiếp các bước, các network sâu hơn trong so sánh của paper lại mắc nhiều lỗi hơn ngay trên dữ liệu huấn luyện. ResNet giữ sẵn đầu vào và chỉ giao cho các layer mới việc tính phần cần sửa. Ví dụ minh họa: nhận 10, cần trả 11 thì phần cần sửa là 1. Nếu không cần sửa, phần đó là 0; đầu vào được giữ nguyên. Phần cần sửa gọi là **residual**.
>
> **Phân tích kỹ thuật.** Xét block trong đó hai nhánh có cùng kích thước. Block cộng đầu vào với phần sửa do các layer tính: $y=x+F(x)$. Ở đây $x$ là đầu vào, $F(x)$ là phần sửa và $y$ là kết quả phép cộng, trước ReLU. Nhánh đưa $x$ thẳng tới phép cộng gọi là **shortcut**.

## 7. Linter: các luật (thực thi bởi `scripts/lint_guide.py`)

`error` chặn render và kích hoạt vòng sửa (tối đa 3 vòng; vẫn lỗi thì dừng, không render). `warn` chỉ ghi vào `lint-report.md`. Bảng luật đầy đủ nằm ở đầu `scripts/lint_guide.py`; tóm tắt:

| Mức | Luật |
| --- | --- |
| error | L-01 nhãn nguồn inline · L-02 chú thích số hoặc mục chú thích nguồn · L-03 cụm từ cấm · L-04 đại từ hội thoại · L-05 thuật ngữ tự chế · L-06 ngoặc lồng · L-07 số không có trong research file · L-08 claim `unverified` xuất hiện · L-09 danh sách H2 sai template (kể cả có mục Tài liệu tham khảo) · L-10 link tới `.md` · L-18 khối đầu trang có câu giới thiệu đối tượng · L-19 dưới 2 hình · L-20 công thức trong code block · L-26 URL thô |
| warn | L-11 câu dài (> 35 token) · L-12 trung bình token/câu (> 24) · L-13 nhiều ngoặc hoặc `;` · L-14 ví von quá 2 phép · L-15 ngân sách độ dài (3.800–5.200 từ) · L-16 lặp ý giữa hai mục · L-17 bullet > 35 từ · L-21 hơn 2 số ablation trong các đoạn mở đầu · L-22 "không giải thích cơ chế" không có câu giải thích kế tiếp · L-24 "Thứ nhất … Thứ ba" trong một đoạn · L-25 một công trình ngoài paper kèm hơn 1 con số (tên công trình lấy từ cột Claim của các dòng `verified` trong bảng đăng ký: phần trước dấu `(`, `:` hoặc `,` đầu tiên, nên viết claim bắt đầu bằng tên ngắn của công trình) · L-27 ô bảng > 20 từ · L-28 `[Ngoài paper]` trong research file thiếu trạng thái · L-29 mục 1 đến 6 hoặc một kỹ thuật cốt lõi không mở bằng đoạn văn nền |

L-23 (đoạn Deep Dive trùng Overview) và bản `overview`/`deep` của L-11, L-12, L-15, L-21 chỉ còn dùng cho cặp nháp cũ của `attention-is-all-you-need`.

**Kiểm tra biên tập bắt buộc, không do linter thực hiện:** kiểm dạy lại và rà thuật ngữ theo `guide.md` §2.4 trước cổng B (DEC-033); rà mã vị trí nguồn trong văn xuôi, bảng, caption, alt text và hình tự vẽ (DEC-028). L-29 kiểm kiểu khối mở đầu, không kiểm người mới có hiểu được hay không. Không coi lint 0 error là đã qua các bước này.

## 8. Renderer: các quy định (thực thi bởi `scripts/build_pdf.py`)

A4, lề khoảng 21 mm; một font body (Noto Serif), một font heading (Noto Sans Bold), mono cho code; body 10,5 pt, bảng 9,2 pt, caption 9,2 pt; line-height khoảng 1,4; heading đánh số, không đường kẻ ngang; một màu nhấn. Công thức LaTeX dựng bằng matplotlib mathtext (STIX) thành ảnh PNG, inline căn theo đường cơ sở của chữ và có lề dọc nhỏ để không làm dãn dòng; dấu thập phân trong công thức viết `0{,}75`. Hình không bị cắt qua trang. Hình cao (ví dụ sơ đồ kiến trúc dọc) bị giới hạn chiều cao tối đa 330 pt. Khi một hình không vừa chỗ còn lại, các đoạn văn liền sau được xếp lên lấp chỗ trống trước, rồi hình sang trang sau. Bảng không bị cắt mất header: bảng không vừa chỗ còn lại sẽ tách theo hàng, lặp header, mỗi phần có ít nhất 3 hàng và không để một hàng lẻ ở trang cuối; nếu chỗ còn lại nhỏ (dưới 25% trang) thì chuyển nguyên bảng sang trang sau. Heading cần ít nhất 100 pt phía dưới, nếu không sang trang mới. Hình đủ lớn để đọc nhãn; sơ đồ kiến trúc rộng bằng khổ chữ; chỉ dùng hình gốc của paper hoặc hình tự vẽ. URL dạng link text; link chéo giữa hai bản trỏ tới `.pdf`. Header: tên ngắn của paper và loại tài liệu (từ trang 2); footer: số trang.

**Nghiệm thu render:** không bảng hay hình nào bị cắt qua trang mà mất header; không URL thô; không tiêu đề cột xuống dòng; không trang nào chủ yếu chỉ chứa chú thích nguồn.

## 9. Quy trình viết một lần và tài liệu cũ (DEC-023)

**Quy trình.** Một bản Markdown theo thứ tự H2 của §4, không viết hai bản rồi gộp:

1. Mở đầu bằng vấn đề và một cách nhìn cụ thể; viết lớp nền trước ở các vị trí quy định trong §3.
2. Ở nơi có hai lớp, đặt dấu mốc `Phân tích kỹ thuật.` rồi nối trực giác với cấu hình, cơ chế, bằng chứng và đánh giá. Giữ nguyên các điều kiện và câu rào cạnh đúng nhận định.
3. Kiểm dạy lại, rà thuật ngữ và sửa ngay trong cùng bản theo `guide.md` §2.4. Sau khi đạt, đối chiếu nguồn ở cổng B; không dùng lượt dạy lại để thay lượt đối chiếu.

**Tài liệu cũ.** Năm tài liệu của lô DEC-022 (`alexnet`, `gradient-based-learning-applied-to-document-recognition`, `vgg`, `inception-googlenet`, `resnet`) được tạo theo quy trình hai nháp rồi gộp (DEC-021): `_sources/`, `<slug>-merge-report.md` và `scripts/merge_check.py` chỉ còn phục vụ năm paper đó, paper mới không tạo chúng. Các tài liệu đó có cùng skeleton H2 nên dùng cùng linter; chạy lại linter có thể báo thêm L-21 hoặc L-29 (đoạn mở đầu thiếu hoặc nhiều số) vì hai luật này được thêm sau. `attention-is-all-you-need` còn cặp nháp `overview` và `deep`, chờ duyệt.
