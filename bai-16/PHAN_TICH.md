# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thông thường | Trường hợp biên |
|---|---|---|---|
| `choose_count_v1(n, k)` | Hai số nguyên, số ô có sẵn và số ô cần chọn | Số nguyên đếm các cách chọn, không kể thứ tự | Trả 0 nếu `n <= 0`, `k < 0` hoặc `k > n`. Với `n > 0`, trả 1 nếu `k = 0` hoặc `k = n`. |
| `choose_count_v2(n, k)` | Cùng đầu vào với phiên bản 1 | Cùng kết quả, tính bằng phép nhân và chia nguyên | Cùng quy tắc với phiên bản 1, kể cả khi kết quả có 89 chữ số như `C(300,150)`. |
| `prize_message(n, k)` | Hai số nguyên, số ô có sẵn và số ô người chơi chọn | Chuỗi như “Có 10 cách chọn 2 ô trong 5 ô.” | Nếu `n <= 0` hoặc `k <= 0`, trả “Dữ liệu trò chơi không hợp lệ.” Nếu cả hai dương và `k > n`, trả “Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô.” Với bản đồ 40 và 300 ô, dùng phiên bản 2 để tính chính xác trong giới hạn 2 giây. |

Hai hàm đếm hiện trả 0 cho `(0, 0)`. Quy ước tổ hợp `C(0,0) = 1` và bẫy “chọn hết hoặc không chọn” cho kết quả kỳ vọng là 1 nếu áp dụng cho cả tập rỗng. Bộ kiểm tra có sẵn chưa bao phủ trường hợp này. Thông báo trò chơi vẫn báo dữ liệu không hợp lệ với `(0, 0)`.

## 2. Giải pháp 1 — Đệ quy có ghi nhớ

Chia các cách chọn thành hai nhóm dựa trên việc có chọn ô cuối hay không. Lưu kết quả từng cặp `(n, k)` bằng `lru_cache` trong phạm vi một lần gọi hàm đếm để dùng lại khi hai nhánh gặp cùng bài toán con. Với 5 ô chọn 2, hai nhóm có lần lượt `C(4,1) = 4` và `C(4,2) = 6` cách.

```text
Xử lý n, k ngoài phạm vi và các trường hợp chọn 0 hoặc chọn hết.
Định nghĩa Pascal(a, b) với bộ nhớ đệm:
    Nếu b = 0 hoặc b = a, trả 1.
    Trả Pascal(a − 1, b − 1) + Pascal(a − 1, b).
Trả Pascal(n, k).
```

- **Cơ sở.** Chọn 0 ô hoặc chọn hết có đúng 1 cách.
- **Phần ghép.** Cộng số cách chọn ô cuối với số cách bỏ ô cuối. Hai nhóm rời nhau.
- **Tiến về cơ sở.** Mỗi bước giảm số ô còn xét đi 1. Nhánh chọn ô cuối giảm cả số ô cần chọn đi 1.
- **Độ sâu.** Khi `0 < k < n`, tối đa `n − 1` khung của hàm Pascal, cộng khung hàm đếm bên ngoài. Nhánh sâu nhất có thể đi đến `(2, 1)` trước khi chạm biên.

## 3. Giải pháp 2 — Tích lũy hệ số nhị thức

Đặt `r = min(k, n − k)` vì chọn những ô giữ lại tương đương xác định những ô bỏ đi. Từ `C(n,0) = 1`, lần lượt tính `C(n,i) = C(n,i−1) × (n−i+1) / i`. Nhân trước rồi chia nguyên vì tử số tại mỗi bước chia hết cho `i`. Với 5 ô chọn 2, giá trị tích lũy lần lượt là 1, 5 và 10.

```text
Xử lý n, k ngoài phạm vi và các trường hợp chọn 0 hoặc chọn hết.
r ← min(k, n − k)
kết_quả ← 1
Với i từ 1 đến r:
    kết_quả ← (kết_quả × (n − i + 1)) // i
Trả kết_quả.
```

Mỗi bước chỉ cần kết quả của bước trước, nên vòng lặp giữ được một biến tích lũy với độ sâu call stack cố định.

## 4. Đo thời gian và số lời gọi

Đo trực tiếp hai hàm đếm bằng `timeit.repeat`, mỗi lượt chạy 2.000 lần và lặp 5 lượt. Bảng ghi thời gian trung bình mỗi lần gọi ở lượt nhanh nhất. Mỗi lần gọi phiên bản 1 tạo cache mới. Đếm riêng bằng `cache_info()`, lấy tổng lượt trúng và trượt cache. Phiên bản 2 có một lời gọi hàm đếm và bảng ghi thêm số bước lặp.

| n, k | Phiên bản 1 (giây) | Phiên bản 2 (giây) | Lời gọi Pascal (tính mới + trúng cache) | Bước lặp phiên bản 2 |
|---|---:|---:|---:|---:|
| 16, 8 | 0.000018094 | 0.000000448 | 129 (80 + 49) | 8 |
| 18, 9 | 0.000024053 | 0.000000486 | 163 (99 + 64) | 9 |
| 20, 10 | 0.000028769 | 0.000000519 | 201 (120 + 81) | 10 |
| 22, 11 | 0.000033026 | 0.000000545 | 243 (143 + 100) | 11 |

Máy đo dùng CPython 3.14.5 trên Windows 11, CPU Intel Core i7-12700F. Bộ kiểm tra đạt 6/6 mục, gồm kiểm tra hai thông báo cho `(40, 20)` và `(300, 150)` trong tổng cộng 2 giây. Sáu dòng chạy thử khớp đề.

## 5. So sánh

Bảng tính theo số phép toán số nguyên và số giá trị lưu. Chi phí của một phép toán và kích thước của một giá trị đều tăng theo số chữ số của kết quả.

| Tiêu chí | Phiên bản 1 | Phiên bản 2 |
|---|---|---|
| Thời gian | `O(k(n−k))` khi `0 < k < n`, do có `k(n−k)` trạng thái chưa chạm biên | `O(min(k, n−k))` bước |
| Bộ nhớ phụ, kể cả call stack | `O(k(n−k))` trạng thái trong cache và `O(n)` khung đệ quy | `O(1)` giá trị số nguyên và độ sâu call stack cố định |
| Kết quả đo | Khoảng 18,09–33,03 µs mỗi lần | Khoảng 0,45–0,55 µs mỗi lần |
| Dễ đọc và bảo trì | Hai nhánh bám sát lập luận chọn hoặc bỏ ô cuối. Cần theo dõi cache và độ sâu. | Vòng lặp ngắn. Cần giải thích tính đối xứng và vì sao chia nguyên cho kết quả chính xác. |
| Phù hợp với trò chơi | Phù hợp để minh họa công thức Pascal và kiểm tra chéo kết quả nhỏ. | Phù hợp với bản đồ lớn nhờ ít phép tính, ít giá trị cần lưu và không tăng độ sâu call stack. |

`prize_message` dùng phiên bản 2. Phương án này nhanh hơn ở cả bốn cỡ đo, tính `C(300,150)` bằng 150 bước số nguyên và vượt qua kiểm tra giới hạn 2 giây.

## 6. Chạy tay 5 hộp chọn 2

Phiên bản 1 xét nhánh chọn ô cuối trước. Dấu `*` đánh dấu bài toán đã có kết quả trong cache.

```text
C(5,2) = 10
├─ C(4,1) = 4
│  ├─ C(3,0) = 1
│  └─ C(3,1) = 3
│     ├─ C(2,0) = 1
│     └─ C(2,1) = 2
│        ├─ C(1,0) = 1
│        └─ C(1,1) = 1
└─ C(4,2) = 6
   ├─ C(3,1) = 3 *
   └─ C(3,2) = 3
      ├─ C(2,1) = 2 *
      └─ C(2,2) = 1
```

Có 13 lời gọi Pascal, gồm 11 trạng thái tính mới và 2 lượt lấy kết quả đã lưu.

| Bước | Phiên bản 2 | Kết quả |
|---:|---|---:|
| 0 | Khởi tạo `C(5,0)` | 1 |
| 1 | `(1 × 5) // 1` | 5 |
| 2 | `(5 × 4) // 2` | 10 |

Phiên bản 2 có 2 bước tính sau khi khởi tạo, mỗi hệ số được tính một lần.
