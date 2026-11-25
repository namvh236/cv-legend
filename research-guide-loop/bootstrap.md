# Task: Bootstrap `research-guide-loop`

Bạn đang được giao nhiệm vụ **khởi tạo cấu trúc và context cho một research project** có mục tiêu xây dựng các bản hướng dẫn đọc hiểu research papers bằng **tiếng Việt**.

Thư mục hiện tại là:

```text
research-guide-loop/
```

Trong thư mục đã có hai file được viết trước:

```text
papers.md
prompt.md
```

Đây là **nguồn thông tin chính** về project.

## 1. Việc đầu tiên: đọc và hiểu project

Trước khi tạo hoặc sửa bất kỳ file nào:

1. Đọc toàn bộ `papers.md`.
2. Đọc toàn bộ `prompt.md`.
3. Suy ra từ hai file này:
   - project này nhằm mục đích gì;
   - người dùng muốn đạt được điều gì;
   - loại papers nào đang được nghiên cứu;
   - cách người dùng muốn được hướng dẫn đọc paper;
   - workflow của agent khi xử lý một paper;
   - những thông tin nào cần được theo dõi trong quá trình research;
   - trạng thái hiện tại của project nếu có thông tin được xác định rõ.

**Không hỏi lại người dùng những thông tin đã có trong `papers.md` hoặc `prompt.md`.**

---

# 2. Mục tiêu của task

Sau khi đọc hai file trên, hãy biến thư mục này thành một **research context / research memory system** để các agent khác nhau có thể mở thư mục lên và hiểu project mà **không cần người dùng mô tả lại từ đầu**.

Hãy tạo và điền nội dung ban đầu cho các file:

```text
overview.md
plan.md
working.md
results.md
decisions.md
questions.md
changelog.md
```

Không được thay đổi ý nghĩa hoặc nội dung gốc của:

```text
papers.md
prompt.md
```

trừ khi thực sự cần thiết để sửa lỗi rõ ràng về format hoặc contradiction.

---

# 3. Vai trò của từng file

## `overview.md`

Đây là **stable context** của project.

File này phải trả lời được:

> Project này là gì? Tại sao tồn tại? Người dùng muốn đạt được điều gì? Agent cần đóng vai trò gì?

Nội dung nên bao gồm:

- Project objective
- Research/learning objective
- Đối tượng người dùng
- Cách project hoạt động
- Paper-reading workflow ở mức tổng quan
- Phạm vi project
- Những thứ nằm ngoài phạm vi
- Output mong muốn
- Các nguyên tắc quan trọng cần duy trì lâu dài

Không đưa các task ngắn hạn hoặc trạng thái experiment vào đây.

File này cần tương đối ổn định và chỉ thay đổi khi bản chất của project thay đổi.

---

## `plan.md`

Đây là **roadmap của project**.

Hãy xây dựng kế hoạch dựa trên `papers.md` và `prompt.md`.

Kế hoạch nên mô tả:

- các phase chính;
- thứ tự xử lý papers;
- các nhóm/chủ đề nghiên cứu nếu có;
- các milestone;
- ưu tiên hiện tại;
- những việc cần hoàn thành để project đạt mục tiêu.

Phân biệt rõ:

```text
planned
in_progress
completed
blocked
```

Không đánh dấu một task là `completed` nếu không có bằng chứng từ các file hiện tại.

Nếu chưa có đủ thông tin để xác định trạng thái, sử dụng:

```text
unknown
```

thay vì tự suy đoán.

---

## `working.md`

Đây là **current working state**.

Mục đích là để một agent mới đọc file này có thể hiểu:

> "Hiện tại project đang ở đâu và việc quan trọng tiếp theo là gì?"

Bao gồm:

- Current focus
- Current paper / papers đang được xử lý
- Current task
- Current hypothesis hoặc mục tiêu đang theo đuổi
- Những việc đã bắt đầu nhưng chưa xong
- Blockers
- Next actions
- Thông tin agent cần chú ý khi tiếp tục công việc

Nếu project hiện tại chưa thực sự bắt đầu xử lý paper, hãy ghi rõ trạng thái này.

**Không được giả định rằng paper nào đã được đọc, phân tích hoặc hoàn thành nếu `papers.md` không chứng minh điều đó.**

---

## `results.md`

Đây là **knowledge / evidence đã được xác nhận**.

Chỉ đưa vào đây những kết quả hoặc kiến thức có căn cứ từ những file hiện có.

Ví dụ:

- kết quả đã được xác nhận;
- paper đã hoàn thành;
- insight đã được rút ra;
- comparison đã được xác nhận;
- quyết định dựa trên evidence.

Không biến file này thành nơi chứa hypothesis.

Nếu project chưa có kết quả, hãy tạo structure phù hợp nhưng ghi rõ:

```text
No validated results yet.
```

Không bịa kết quả.

---

## `decisions.md`

Đây là **decision log**.

Mục đích là lưu:

> Chúng ta đã quyết định điều gì và tại sao?

Mỗi decision nên có format gần như:

```md
## DEC-XXX — Title

Date:
Decision:
Reason:
Evidence:
Impact:
```

Có thể ghi:

- quyết định về workflow;
- cách xử lý paper;
- tiêu chuẩn output;
- cách tổ chức research;
- lựa chọn technical approach;
- những thứ cố tình không làm.

Chỉ tạo decision khi thực sự có decision được suy ra từ project hiện tại.

Không tự tạo decision giả.

---

## `questions.md`

Đây là **open questions / unknowns**.

Liệt kê những vấn đề project cần trả lời trong tương lai.

Có thể chia thành:

- Research questions
- Paper questions
- Methodology questions
- Comparison questions
- Open technical questions
- Future investigation

Mỗi câu hỏi có thể có:

```text
status:
priority:
related_papers:
notes:
```

Mục tiêu là giúp agent phân biệt:

```text
What we know
vs
What we believe
vs
What we still need to know
```

---

## `changelog.md`

Đây là **lịch sử thay đổi của research project**.

Tạo entry đầu tiên cho lần bootstrap này.

Ví dụ:

```md
## YYYY-MM-DD — Project Bootstrap

- Initialized research-guide-loop context.
- Created project overview.
- Created research plan.
- Created working state.
- Created knowledge/result structure.
- Created decision and question tracking.
```

Các agent sau này sẽ cập nhật file này khi có thay đổi quan trọng đối với project state.

Không cần ghi mọi thay đổi nhỏ.

---

# 4. Nguyên tắc về tính chính xác

Đây là phần rất quan trọng.

Bạn đang **bootstrap context**, không phải sáng tác research history.

Do đó:

### Không được tự bịa

Không được tự tạo:

- paper đã đọc;
- experiment đã chạy;
- kết quả accuracy;
- conclusion;
- research contribution;
- decision;
- task đã hoàn thành;
- thời gian hoặc deadline chưa được cung cấp.

### Khi chưa biết

Hãy ghi:

```text
unknown
not yet defined
not yet started
```

thay vì đoán.

### Khi có mâu thuẫn

Nếu `papers.md` và `prompt.md` chứa thông tin mâu thuẫn:

1. phát hiện contradiction;
2. không tự chọn một bên nếu không có cơ sở;
3. ghi contradiction vào `questions.md` hoặc `working.md`;
4. giữ nguyên source files.

---

# 5. Nguyên tắc phân biệt trạng thái thông tin

Trong toàn bộ project hãy phân biệt rõ 4 loại:

```text
FACT
HYPOTHESIS
DECISION
TODO
```

Ví dụ:

```text
FACT:
Paper X is in the paper list.

HYPOTHESIS:
Paper X may provide a useful improvement over Paper Y.

DECISION:
Paper X will be studied before Paper Y.

TODO:
Create the Vietnamese guide for Paper X.
```

Không được biến hypothesis thành fact.

---

# 6. Nguyên tắc dành cho agent đọc project sau này

Hãy thiết kế các file sao cho một agent mới có thể hiểu project theo thứ tự:

```text
overview.md
    ↓
plan.md
    ↓
working.md
    ↓
papers.md
    ↓
results.md
    ↓
decisions.md
    ↓
questions.md
```

Trong đó:

- `overview.md` = hiểu project;
- `plan.md` = hiểu roadmap;
- `working.md` = hiểu current state;
- `papers.md` = hiểu paper backlog / paper knowledge;
- `results.md` = hiểu những gì đã biết;
- `decisions.md` = hiểu tại sao project đi theo hướng hiện tại;
- `questions.md` = hiểu những gì còn chưa giải quyết.

`prompt.md` là **instruction layer**, tức là mô tả agent phải làm việc như thế nào.

---

# 7. Nguyên tắc cập nhật về sau

Các file phải được thiết kế để có thể tiếp tục update.

Khi agent hoàn thành một task:

```text
working.md
    ↓
results.md
    ↓
decisions.md
    ↓
plan.md
    ↓
changelog.md
```

Không nhất thiết phải sửa tất cả file mỗi lần.

Chỉ cập nhật file khi information thuộc responsibility của file đó thay đổi.

Ví dụ:

Một paper vừa được phân tích xong:

- `working.md`: chuyển current task;
- `results.md`: thêm những insight đã xác nhận;
- `plan.md`: đánh dấu task completed;
- `questions.md`: đóng hoặc cập nhật câu hỏi liên quan;
- `changelog.md`: ghi lại milestone.

---

# 8. Yêu cầu format

Các file đều sử dụng Markdown.

Ưu tiên:

- heading rõ ràng;
- cấu trúc dễ scan;
- bảng khi hữu ích;
- checklist cho task;
- status rõ ràng;
- tránh prose dài không cần thiết.

Không biến các file state thành essay.

Thông tin quan trọng cần nằm ở vị trí dễ đọc đối với cả người và agent.

---

# 9. Yêu cầu cuối cùng

Sau khi tạo xong các file:

```text
overview.md
plan.md
working.md
results.md
decisions.md
questions.md
changelog.md
```

hãy kiểm tra:

1. Các file có nhất quán với nhau không?
2. Có thông tin nào bị duplicate không?
3. Có thông tin nào bị suy đoán mà không có evidence không?
4. Một agent mới chỉ đọc folder này có thể hiểu project ở mức đủ để tiếp tục công việc không?
5. `working.md` có thể hiện chính xác current state không?
6. `plan.md` có phân biệt rõ completed / in-progress / planned không?
7. `results.md` có chỉ chứa validated knowledge không?
8. `decisions.md` có phân biệt decision với hypothesis không?
9. `questions.md` có chỉ ra những unknown quan trọng không?

Nếu phát hiện vấn đề, sửa trực tiếp các file vừa tạo.

Sau cùng, output một **bootstrap summary ngắn gọn** gồm:

```text
Project:
Current state:
Main objective:
Current priority:
Open questions:
Next action:
```

Không cần giải thích dài dòng về quá trình bạn đã làm.