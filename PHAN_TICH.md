# Phân tích và thiết kế: Highlands Membership CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp đặc biệt / dữ liệu sai |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không cần nhập; dùng list hóa đơn hiện tại | Mỗi hóa đơn in một dòng theo thứ tự cũ trước, mới sau; cuối cùng in `Điểm: <p> - Hạng: <hạng>` | List rỗng: in `Chưa có hóa đơn nào.`. Hóa đơn dưới 10.000đ vẫn hiển thị và được 0 điểm. |
| 2. Thêm hóa đơn | Chuỗi số tiền (đồng) | Thêm vào cuối list; in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Chỉ nhận số nguyên từ 1.000 đến 5.000.000. Sai định dạng, số thực, rỗng hoặc ngoài khoảng: in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử không đổi. |
| 3. Đếm hóa đơn lớn | Ngưỡng là số nguyên dương | Đếm các hóa đơn có số tiền `>=` ngưỡng; in `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng không phải số nguyên dương: in `Lỗi: Ngưỡng phải là số nguyên dương`. List rỗng thì kết quả đếm là 0. |
| 4. Hóa đơn lớn nhất | Không cần nhập; dùng list hiện tại | In `Hóa đơn lớn nhất: <tiền>` | List rỗng: hàm `largest` trả `None`, màn hình in `Chưa có hóa đơn nào.`. Một hóa đơn thì chính hóa đơn đó là lớn nhất. |
| 5. Thoát | Chọn `5` | In `Cảm ơn quý khách. Hẹn gặp lại!` và kết thúc | Lựa chọn khác `1` đến `5`, kể cả chữ hoặc để trống: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

**Quy tắc tính điểm và hạng:** mỗi hóa đơn nhận `số tiền // 10000` điểm. Tổng điểm dưới 50 là Thành viên, từ 50 là Bạc, từ 100 là Vàng, từ 200 là Kim cương. Ví dụ 9.999đ được 0 điểm, 10.000đ được 1 điểm.

## 2. Luồng chương trình

1. Tạo bản sao lịch sử mẫu bằng `make_bills()` để thao tác không làm thay đổi dữ liệu mẫu gốc.
2. Hiện menu và nhận lựa chọn.
3. Nếu chọn 1, in từng hóa đơn theo thứ tự, tính tổng điểm bằng `total_points`, sau đó xác định hạng bằng `tier`.
4. Nếu chọn 2, nhận số tiền và gọi `add_bill`. Nếu hợp lệ thì thêm vào cuối list và tính lại tổng điểm; nếu sai thì in thông báo lỗi, không kết thúc chương trình.
5. Nếu chọn 3, nhận ngưỡng. Chỉ khi ngưỡng là số nguyên dương mới gọi `count_big` và in số lượng hóa đơn đạt ngưỡng.
6. Nếu chọn 4, gọi `largest`. Nếu kết quả là `None` thì báo chưa có hóa đơn; ngược lại in hóa đơn lớn nhất.
7. Nếu chọn 5, in lời cảm ơn và kết thúc. Với lựa chọn không hợp lệ, báo lỗi rồi quay lại bước 2.

Mã giả:

```text
bills = make_bills()
lặp:
    hiển thị menu
    choice = nhập lựa chọn
    nếu choice == 1: hiển thị lịch sử, tổng điểm và hạng
    nếu choice == 2: nhập tiền, kiểm tra và thêm hóa đơn
    nếu choice == 3: nhập ngưỡng, kiểm tra và đếm hóa đơn
    nếu choice == 4: tìm và hiển thị hóa đơn lớn nhất
    nếu choice == 5: in lời cảm ơn và dừng
    trường hợp còn lại: in lỗi lựa chọn
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `total_points(bills)` | List rỗng trả về `0`. | Lấy `bills[0] // 10000`, cộng với `total_points(bills[1:])`. | Mỗi lần gọi bỏ đi một phần tử. List hữu hạn nên cuối cùng thành list rỗng. |
| `count_big(bills, threshold)` | List rỗng trả về `0`. | Cộng `1` nếu phần tử đầu `>= threshold`, nếu không cộng `0`; sau đó gọi với `bills[1:]`. | Mỗi lần gọi giảm độ dài list một phần tử, cuối cùng list rỗng. |
| `largest(bills)` | List rỗng trả `None`; list có một phần tử trả chính phần tử đó. | Tìm lớn nhất của `bills[1:]`, rồi so sánh với `bills[0]` và trả về số lớn hơn. | Mỗi lần gọi giảm độ dài list; đến khi còn một phần tử thì trả kết quả và các lời gọi trước lần lượt kết thúc. |

### Chuỗi lời gọi `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
                  = 12 + total_points([59000])
                                  = 5 + total_points([])
                                                  = 0

Kết quả trả ngược:
total_points([])                         = 0
total_points([59000])                    = 5 + 0  = 5
total_points([120000, 59000])            = 12 + 5 = 17
total_points([45000, 120000, 59000])     = 4 + 17 = 21
```

Ba hàm tính toán chỉ đọc list, không gán, thêm, xóa hoặc sắp xếp phần tử nên không làm thay đổi lịch sử hóa đơn.

## 4. Hội viên có 5.000 hóa đơn

Với cách đệ quy hiện tại, mỗi lần gọi xử lý một phần tử và gọi tiếp với phần list còn lại. Vì vậy, 5.000 hóa đơn tạo ra khoảng 5.000 mức gọi hàm (cộng thêm lời gọi ở trường hợp cơ sở). Python thường giới hạn độ sâu đệ quy mặc định khoảng 1.000 mức, nên chương trình có thể phát sinh `RecursionError` trước khi xử lý hết 5.000 hóa đơn.

Ngoài ra, biểu thức `bills[1:]` tạo list con mới ở mỗi lần gọi. Do đó, việc cắt list lặp lại có thể làm tổng thời gian và lượng cấp phát dữ liệu tăng theo bậc hai, xấp xỉ `O(n²)`. Đệ quy phù hợp để luyện tư duy tách phần tử đầu và phần còn lại theo yêu cầu bài tập, nhưng không tối ưu cho lịch sử rất lớn. Nếu hệ thống thực tế cần xử lý hàng nghìn hóa đơn, nên cân nhắc vòng lặp hoặc cách duyệt không tạo list con; tuy nhiên bài này yêu cầu ba hàm phải dùng đệ quy.
