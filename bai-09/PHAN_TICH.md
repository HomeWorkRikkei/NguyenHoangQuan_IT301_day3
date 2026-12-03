# Phân tích và thiết kế giải pháp — Bài 9: Tra cứu giao dịch theo mã cho tổng đài MoMo

## 1. Phân tích Input / Output

Hàm `normalize(code: str) -> str` (có sẵn): nhận chuỗi `code`, loại bỏ khoảng trắng đầu/cuối và chuyển thành chữ in hoa (`code.strip().upper()`).

### 1.1. `find_transaction(codes: list[str], target: str, index: int = 0) -> int`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch theo thứ tự thời gian (chỉ số `0`-based).
  - `target` (`str`): mã giao dịch cần tìm.
  - `index` (`int`, mặc định `0`): vị trí bắt đầu xét theo đệ quy.
- **Output (`int`):** trả về chỉ số `0`-based đầu tiên từ `index` trở đi có `normalize(codes[i]) == normalize(target)`.
  - **Trường hợp thường:** trả về chỉ số `0`-based của giao dịch khớp đầu tiên (ví dụ `0`, `2`, ...).
  - **Bẫy 1 (Chữ thường, thừa khoảng trắng):** chuẩn hóa cả `codes[i]` và `target` trước khi so sánh nên vẫn khớp và trả về chỉ số `0`-based tương ứng.
  - **Bẫy 2 (Mã bị trùng):** dừng ngay tại lần xuất hiện đầu tiên tính từ `index`, trả về chỉ số `0`-based đầu tiên đó.
  - **Bẫy 3 (Danh sách rỗng `codes = []`):** `index >= len(codes)` ngay từ đầu, trả về `-1`, không lỗi.
  - **Bẫy 4 (`target` trống sau chuẩn hóa):** nếu không có chuỗi rỗng khớp trong `codes`, trả về `-1` (xử lý thông báo rỗng chủ yếu ở `search_message`).
  - **Bẫy 5 (Danh sách 600 phần tử, mã ở cuối):** duyệt đệ quy tới `index = 599`, trả về `599` mà không cắt list và không vượt giới hạn đệ quy mặc định.

### 1.2. `count_matches(codes: list[str], target: str, index: int = 0) -> int`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch.
  - `target` (`str`): mã giao dịch cần đếm.
  - `index` (`int`, mặc định `0`): vị trí bắt đầu đếm.
- **Output (`int`):** tổng số phần tử từ `index` đến hết `codes` khớp với `target` sau khi chuẩn hóa.
  - **Trường hợp thường:** trả về số lần xuất hiện (`1` nếu có một mã khớp, `0` nếu không khớp).
  - **Bẫy 1 (Chữ thường, thừa khoảng trắng):** đếm chính xác sau khi chuẩn hóa cả hai vế.
  - **Bẫy 2 (Mã bị trùng):** trả về tổng số lần xuất hiện từ `index` trở đi (ví dụ `2` nếu trùng 2 lần).
  - **Bẫy 3 (Danh sách rỗng):** trả về `0`, không lỗi.
  - **Bẫy 4 (`target` trống sau chuẩn hóa):** trả về `0` nếu danh sách không chứa mã rỗng sau chuẩn hóa.
  - **Bẫy 5 (Danh sách 600 phần tử):** đếm hết tới `index = 600` (`>= len(codes)`), trả về tổng số lần khớp.

### 1.3. `search_message(codes: list[str], target: str) -> str`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch.
  - `target` (`str`): chuỗi mã giao dịch nhân viên nhập.
- **Output (`str`):** chuỗi thông báo hiển thị cho tổng đài viên (số dòng đánh số `1`-based, tức `first_pos + 1`).
  - **Trường hợp thường (tìm thấy 1 lần):** `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng <dòng_1_based>."`
  - **Không tìm thấy:** `"Không tìm thấy giao dịch <MÃ_CHUẨN_HÓA>."`
  - **Bẫy 1 (Chữ thường, thừa khoảng trắng):** in ra mã đã chuẩn hóa (ví dụ `"mm2405 "` -> `"MM2405"`).
  - **Bẫy 2 (Mã bị trùng):** `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng <dòng_đầu> (mã xuất hiện <số_lần> lần, cần kiểm tra trùng)."`
  - **Bẫy 3 (Danh sách rỗng):** `"Không tìm thấy giao dịch <MÃ_CHUẨN_HÓA>."` (nếu `target` không rỗng sau chuẩn hóa).
  - **Bẫy 4 (`target` trống sau chuẩn hóa, ví dụ `"   "`):** `"Mã giao dịch trống, vui lòng nhập lại."`
  - **Bẫy 5 (Danh sách 600 phần tử, mã ở cuối):** `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng 600."` (hoặc kèm cảnh báo trùng nếu có).

---

## 2. Ba câu hỏi kiểm tra đệ quy (Lesson 01)

### 2.1. `find_transaction(codes, target, index=0)`
1. **Trường hợp cơ sở:**
   - `index >= len(codes)`: đã xét hết danh sách mà không tìm thấy -> trả về `-1`.
   - `normalize(codes[index]) == normalize(target)`: tìm thấy phần tử khớp đầu tiên -> trả về `index`.
2. **Tiến tới cơ sở:** mỗi lời gọi đệ quy tăng `index` thêm `1` (`index + 1`), tiến dần về `len(codes)`.
3. **Phần ghép từ kết quả bài toán con:** không cần gộp phức tạp; kết quả trả về của bài toán con `find_transaction(codes, target, index + 1)` chính là đáp án cần trả về ở khung gọi hiện tại.

### 2.2. `count_matches(codes, target, index=0)`
1. **Trường hợp cơ sở:** `index >= len(codes)` -> không còn phần tử nào để xét, trả về `0`.
2. **Tiến tới cơ sở:** mỗi lời gọi đệ quy tăng `index` thêm `1` (`index + 1`), tiến dần tới `len(codes)`.
3. **Phần ghép từ kết quả bài toán con:** gọi `current_match = 1` nếu `normalize(codes[index]) == normalize(target)`, ngược lại `0`; sau đó ghép bằng phép cộng: `current_match + count_matches(codes, target, index + 1)`.

---

## 3. Thiết kế giải pháp: Cắt `codes[1:]` vs Truyền `index`

- **Cắt `codes[1:]`:** mỗi lần gọi đệ quy tạo ra một list mới có độ dài giảm dần (`n - 1`, `n - 2`, ..., `0`).
  - Tổng số phần tử bị sao chép qua toàn bộ chuỗi đệ quy là:
    $$\sum_{k=1}^{n-1} k = \frac{n(n - 1)}{2}$$
  - Với $n = 600$, tổng số phần tử bị sao chép là:
    $$\frac{600 \times 599}{2} = 179.700\text{ phần tử}$$
- **Truyền `index`:** giữ nguyên tham chiếu tới `codes` và chỉ truyền số nguyên `index`.
  - Tổng số phần tử của danh sách bị sao chép là **0** phần tử.
  - Tiết kiệm bộ nhớ và tránh chi phí sao chép trên bộ nhớ đệm dùng chung.

---

## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`

`target` chuẩn hóa là `"C"`, bắt đầu với `index = 0`:

1. Gọi `find_transaction(["A", "B", "C"], "C", index=0)`:
   - `0 < 3`, `normalize("A") == "A" != "C"` -> gọi tiếp với `index = 1`.
2. Gọi `find_transaction(["A", "B", "C"], "C", index=1)`:
   - `1 < 3`, `normalize("B") == "B" != "C"` -> gọi tiếp với `index = 2`.
3. Gọi `find_transaction(["A", "B", "C"], "C", index=2)`:
   - `2 < 3`, `normalize("C") == "C" == "C"` -> chạm trường hợp cơ sở, **trả về `2`**.
4. Quay lui (unwind):
   - Khung `index = 1` nhận `2` -> **trả về `2`**.
   - Khung `index = 0` nhận `2` -> **trả về `2`**.

---

## 5. Call stack & tình huống 5.000 giao dịch (Lesson 03)

### 5.1. Call stack lúc sâu nhất khi tìm mã ở dòng 600 (`index = 599`)
Khi mã nằm ở phần tử cuối (`index = 599` trong danh sách 600 phần tử), call stack mở rộng sâu nhất gồm khoảng 600 khung gọi của `find_transaction` (cộng thêm khung gọi ban đầu từ `search_message` / `__main__`):

```text
[Đỉnh stack - sâu nhất]
  └── find_transaction(codes, target, index=599)  -> khớp "target", trả về 599
  └── find_transaction(codes, target, index=598)  -> trả về 599
  └── ...
  └── find_transaction(codes, target, index=1)    -> trả về 599
  └── find_transaction(codes, target, index=0)    -> trả về 599
  └── search_message(codes, target)
[Đáy stack]