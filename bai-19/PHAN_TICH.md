# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

`danh_muc.py` hiện chứa đoạn nghiên cứu JSON và tự import `category_report` từ chính nó. Bốn hàm nghiệp vụ chưa có trong tệp, nên cả bộ kiểm tra và kịch bản chạy trực tiếp đều dừng ở `ImportError`. Các mục 1–5 mô tả thiết kế theo đề.

## 1. Input / Output

Một danh mục có dạng `(tên, items)` với tên là `str` và `items` là list chứa số tiền nguyên hoặc danh mục con cùng dạng.

| Hàm | Đầu vào | Kết quả | Trường hợp biên |
|---|---|---|---|
| `category_total` | Một danh mục | Tổng `int` của mọi giao dịch trong cây con | Hoàn tiền được cộng dưới dạng số âm. Danh mục rỗng có tổng 0. Hỗ trợ cây 300 cấp. |
| `report_lines` | Một danh mục và `level: int = 0` | `list[str]` theo thứ tự cha trước con, mỗi cấp thụt hai dấu cách | Danh mục rỗng vẫn có dòng tổng `0đ`. Tên trùng vẫn xuất hiện ở từng vị trí. Số âm hiển thị dấu trừ. Cây 300 cấp vẫn sinh đủ dòng. |
| `find_path` | Một danh mục và tên cần tìm `str` | Đường dẫn `str` phân cách bằng ` > `, hoặc `None` nếu không thấy | Chuẩn hóa khoảng trắng và hoa thường. Nếu tên gốc khớp thì trả tên gốc. Tên trùng lấy kết quả đầu tiên theo thứ tự báo cáo. Hỗ trợ cây 300 cấp. |
| `category_report` | Một danh mục | `str` nối các dòng bằng ký tự xuống dòng | Giữ thứ tự, thụt lề và cách hiển thị số tiền của `report_lines`, kể cả danh mục rỗng và cây sâu. |

## 2. Trường hợp cơ sở, phần ghép và độ sâu

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `category_total` | Danh mục không có con chỉ cộng những khoản tiền trực tiếp. Danh mục rỗng trả 0. | Cộng từng khoản tiền hoặc tổng trả về từ danh mục con. | Mỗi lần đệ quy đi xuống một cấp. | Tối đa 300 khung theo cây. |
| `report_lines` | Danh mục không có con sinh một dòng. | Tạo dòng cha từ `category_total`, rồi thêm dòng của từng danh mục con theo thứ tự trong list. | Gọi con với `level + 1`. | Tối đa 300 khung duyệt báo cáo. Khi tính tổng ở cấp sâu, các khung duyệt cha cộng với khung tính tổng vẫn là `O(D)`, cộng thêm các khung gọi bên ngoài và các khung định dạng tiền. |
| `find_path` | Nếu tên hiện tại khớp thì trả tên hiện tại. Nếu duyệt hết các con mà chưa khớp thì trả `None`. | Ghép tên cha vào đầu đường dẫn đầu tiên tìm thấy từ con. | Đệ quy chỉ vào danh mục con và dừng ngay khi có kết quả. | Tối đa 300 khung theo cây. |

Ba hàm trên dùng vòng lặp để xét các phần tử cùng cấp, nên số lượng phần tử ngang cấp không làm tăng độ sâu đệ quy. `category_report` chỉ dùng `"\n".join(...)` vì `report_lines` đã trả về toàn bộ dòng đúng thứ tự.

## 3. Cây tháng 6 và thứ tự gọi report_lines

```text
1 Tháng 6: 985.000đ
├─ 2 Ăn uống: 250.000đ
│  └─ 3 Cà phê: 45.000đ
├─ 4 Di chuyển: 165.000đ
│  ├─ 5 Xe ôm: 65.000đ
│  └─ 6 Xăng: 100.000đ
├─ 7 Hóa đơn: 570.000đ
└─ 8 Giải trí: 0đ
```

Mỗi lời gọi tạo dòng của danh mục hiện tại trước, sau đó duyệt trọn từng cây con từ trái sang phải. Vì vậy, thứ tự gọi cũng là thứ tự các dòng. Các khoản tiền riêng lẻ chỉ tham gia tính tổng.

## 4. Cách truyền kết quả find_path

Khi tìm `" xe  ÔM "`, nhánh Ăn uống trả `None`, nên gốc tiếp tục xét nhánh Di chuyển. Xe ôm khớp sau khi chuẩn hóa và trả tên gốc `Xe ôm`. Di chuyển ghép thành `Di chuyển > Xe ôm`, rồi Tháng 6 ghép thành `Tháng 6 > Di chuyển > Xe ôm`. Kết quả được trả ngay ở từng cấp, nên các nhánh còn lại không được xét. Nếu mọi nhánh đều trả `None`, gốc cũng trả `None`.

## 5. Độ phức tạp

Gọi `N` là tổng số danh mục và giao dịch, `D` là số cấp, `L` là tổng số ký tự của báo cáo và `P` là độ dài đường dẫn tìm được. Bảng giả sử chi phí xử lý mỗi tên và phép cộng là hằng số, đồng thời tính riêng việc sao chép chuỗi đầu ra.

| Hàm | Thời gian xấu nhất | Bộ nhớ kể cả call stack |
|---|---|---|
| `category_total` | `O(N)` | `O(D)` |
| `report_lines` | `O(ND + L)` khi tính lại tổng tại mỗi danh mục và ghép list của con | `O(D + L)` tính cả các dòng được giữ để trả về |
| `find_path` | `O(N + DP)` khi ghép chuỗi trên đường quay lên | `O(D + P)` |
| `category_report` | `O(ND + L)`, kể cả bước nối chuỗi | `O(D + L)`, gồm danh sách dòng và chuỗi kết quả |

Với một chuỗi `D` danh mục, giả sử mỗi danh mục có một giao dịch và mỗi mục trong list tạo một phép cộng vào tổng. Các lượt tính tổng lần lượt thực hiện `2D − 1, 2D − 3, …, 1` phép cộng, tổng cộng `D²`. Trong đó `D(D+1)/2` phép cộng dành cho giao dịch và `D(D−1)/2` phép cộng dành cho tổng của con. Nếu chỉ cấp cuối có một giao dịch thì tổng là `D(D+1)/2` phép cộng. Có thể tính tổng cho mỗi danh mục một lần theo thứ tự con trước cha, rồi dùng kết quả đó khi sinh dòng theo thứ tự cha trước con. Chi phí phần tính tổng giảm xuống `O(N)`.

## Nghiên cứu mở rộng

JSON biểu diễn dữ liệu lồng nhau bằng object và array. Khóa `name` chứa tên danh mục, còn `items` là mảng có thể chứa cả số tiền và object của danh mục con. `json.loads()` đọc chuỗi JSON thành dữ liệu Python, trong đó object thành `dict` và array thành `list`. `json.dumps()` làm chiều ngược lại. JSON không có kiểu tuple riêng, nên tuple Python được ghi thành array và đọc lại thành list theo mặc định.

Hàm `node_to_category` giữ nguyên khoản tiền và chuyển mỗi object thành tuple `(name, converted_items)` bằng cách gọi đệ quy cho từng phần tử trong `items`. Đã kiểm tra riêng việc đọc và chuyển đổi chuỗi tháng 7. Theo cấu trúc đề bài, đoạn nghiên cứu thuộc tệp `nghien_cuu.py` và gọi `category_report` từ `danh_muc.py`.

```json
{
  "name": "Tháng 7",
  "items": [
    {
      "name": "Ăn uống",
      "items": [
        150000,
        {
          "name": "Cà phê",
          "items": [35000, -10000]
        },
        90000
      ]
    },
    {
      "name": "Di chuyển",
      "items": [
        {
          "name": "Xe ôm",
          "items": [30000, 20000]
        }
      ]
    },
    {
      "name": "Giải trí",
      "items": []
    }
  ]
}
```

Báo cáo dự kiến đã đối chiếu bằng cách cộng từng nhánh. Kịch bản hiện tại chưa in được báo cáo vì lỗi import.

```text
Tháng 7: 315.000đ
  Ăn uống: 265.000đ
    Cà phê: 25.000đ
  Di chuyển: 50.000đ
    Xe ôm: 50.000đ
  Giải trí: 0đ
```

### Nguồn

1. [Tài liệu Python về module json](https://docs.python.org/3/library/json.html)
2. [RFC 8259 về định dạng JSON](https://www.rfc-editor.org/rfc/rfc8259.html)
