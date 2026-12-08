# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp lỗi / biên |
|---|---|---|---|
| 1. Xem danh sách | Không có; dùng danh sách `orders` | In từng đơn theo thứ tự: số thứ tự, mã, trạng thái, tiền định dạng `x.xxxđ`; cuối cùng in tổng số đơn | Danh sách rỗng: in `Chưa có đơn nào.` |
| 2. Nhận đơn | Mã đơn (chuỗi), số tiền (chuỗi nhập từ bàn phím, chuyển thành số nguyên) | Thêm `[mã chuẩn hóa, "MOI", số tiền]`; mã được bỏ khoảng trắng đầu/cuối và đổi thành chữ hoa | Mã không theo dạng `PC` + 4 chữ số: `Mã đơn phải có dạng PC và 4 chữ số`. Tiền không phải số nguyên dương: `Số tiền phải là số nguyên dương`. |
| 3. Hủy đơn | Mã đơn (chuỗi) | Mọi đơn cùng mã đang `MOI` chuyển thành `HUY`; in số đơn đã hủy | Không có đơn đang chờ với mã đó: `Không có đơn <mã> đang chờ`. Mã được chuẩn hóa trước khi tìm. |
| 4.1 Bỏ đơn hủy | Không có; thao tác trên `orders` | Loại các đơn `HUY`, giữ thứ tự các đơn `MOI`; in số bị bỏ và số còn lại | Danh sách rỗng hoặc không có đơn hủy: không lỗi, số bị bỏ là 0. |
| 4.2 Gộp trùng liền nhau | Không có; thao tác trên `orders` | Giữ đơn đầu tiên trong mỗi nhóm mã trùng liên tiếp; in số đơn đã gộp và số còn lại | Mã trùng nhưng bị ngăn bởi mã khác thì không gộp (`A, B, A` vẫn giữ nguyên). Danh sách rỗng hợp lệ. |
| 4.3 Đảo thứ tự | Không có; thao tác trên `orders` | Đảo danh sách tại chỗ; in `Đã đảo thứ tự danh sách.` | Danh sách rỗng hoặc một đơn vẫn hợp lệ; một đơn giữ nguyên. |
| Menu chính / menu dọn | Lựa chọn dạng chuỗi | Chuyển tới chức năng tương ứng; lựa chọn 5 kết thúc chương trình | Menu chính: nhập không phải số 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; số ngoài phạm vi in `Lựa chọn không hợp lệ.`. Menu phụ không hợp lệ in `Lựa chọn không hợp lệ.`. |

Các hàm nghiệp vụ thao tác trên dữ liệu và trả kết quả hoặc phát sinh `ValueError`; `input()` và `print()` thuộc phần giao diện menu. Dữ liệu đơn có cấu trúc `[mã đơn, trạng thái, số tiền]`. Mã hợp lệ có đúng 6 ký tự, hai ký tự đầu là `PC` (không phân biệt hoa thường) và bốn ký tự sau là chữ số. Số tiền là số nguyên dương.

## 2. Luồng chương trình

1. Tạo danh sách ban đầu bằng `make_orders()`.
2. Lặp: in menu chính, nhận lựa chọn và xử lý một chức năng.
3. Chức năng 1 in danh sách; chức năng 2 đọc mã và tiền, gọi hàm thêm đơn; chức năng 3 đọc mã, gọi hàm hủy.
4. Chức năng 4 mở menu phụ: bỏ đơn hủy bằng `drop_cancelled`, gộp mã trùng kề nhau bằng `merge_duplicates`, hoặc đảo tại chỗ bằng `reverse_in_place`.
5. Bắt lỗi dữ liệu `ValueError` để in `Lỗi: <thông báo>` và tiếp tục vòng lặp. Lựa chọn thoát in lời chào kết thúc rồi dừng.

Mã giả cho dồn tại chỗ:

```text
write = 0
assignments = 0
for read từ 0 đến n - 1:
    nếu orders[read] cần được giữ:
        orders[write] = orders[read]
        write += 1
        assignments += 1
xóa phần đuôi từ write trở đi
```

Với `drop_cancelled`, điều kiện giữ là trạng thái `MOI`. Với `merge_duplicates`, chỉ ghi phần tử đầu tiên hoặc phần tử có mã khác mã đã ghi gần nhất. `reverse_in_place` dùng hai chỉ số ở hai đầu, hoán đổi rồi tiến dần vào giữa.

## 3. Chạy tay `compact` trên 9 đơn mẫu

Quy ước `read` và `write` là chỉ số bắt đầu từ 0; `write` chỉ tăng khi phần tử được giữ. Mẫu có đơn `MOI` tại các chỉ số 0, 2, 3, 5, 6, 7, 8; hai đơn `HUY` tại 1 và 4.

| Chỉ số đọc | Chỉ số ghi / thao tác | Danh sách mã sau bước (chỉ phần đã được ghi) | Tổng số lần gán |
|---:|---|---|---:|
| 0 | ghi 0: PC1001 | PC1001 | 1 |
| 1 | bỏ PC1002 (HUY) | PC1001 | 1 |
| 2 | ghi 1: PC1003 | PC1001, PC1003 | 2 |
| 3 | ghi 2: PC1003 | PC1001, PC1003, PC1003 | 3 |
| 4 | bỏ PC1004 (HUY) | PC1001, PC1003, PC1003 | 3 |
| 5 | ghi 3: PC1005 | PC1001, PC1003, PC1003, PC1005 | 4 |
| 6 | ghi 4: PC1005 | PC1001, PC1003, PC1003, PC1005, PC1005 | 5 |
| 7 | ghi 5: PC1005 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005 | 6 |
| 8 | ghi 6: PC1006 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 7 |

Kết quả trả về là `(7, 7)`: giữ 7 đơn và thực hiện 7 phép gán. Trong lúc chạy `compact`, chiều dài danh sách vẫn là 9; hai phần tử cuối còn dữ liệu cũ/đã bị ghi đè một phần. `drop_cancelled` sau đó cắt phần đuôi từ chỉ số 7, nên danh sách cuối còn đúng 7 đơn.

## 4. `remove` trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch trên 9 đơn mẫu | Độ phức tạp |
|---|---:|---|
| Xóa từng đơn `HUY` bằng `remove` | 7 phần tử dịch khi xóa PC1002, rồi 2 phần tử dịch khi xóa PC1004; tổng 9 lần dịch trong mẫu này | O(n²) trong trường hợp tổng quát, vì mỗi lần xóa có thể dịch phần đuôi và có thể phải tìm phần tử cần xóa |
| Dồn tại chỗ bằng hai chỉ số | Không dịch đuôi sau từng lần xóa; đọc tối đa n phần tử, ghi các phần tử được giữ, rồi xóa đuôi một lần | O(n) thời gian, O(1) bộ nhớ phụ |

`del orders[kept_count:]` ở cuối được chấp nhận vì chỉ cắt một đoạn đuôi duy nhất sau khi đã dồn các phần tử cần giữ về đầu. Nó không lặp lại thao tác dịch phần đuôi cho từng đơn hủy; tổng lượng công việc tuyến tính theo kích thước danh sách. Cách này vẫn giữ nguyên đối tượng list và giữ nguyên thứ tự các đơn được giữ.

> Ghi chú đối chiếu mã: `compact` hiện khai báo tham số `keep_fn` bắt buộc, trong khi phần kiểm tra gọi `compact(orders)` và `compact([])`. `main.py` còn các `NotImplementedError`; `don_thuoc.py` cũng chưa có một số hàm được `main.py` và kiểm tra sử dụng (`money`, `add_order`). Vì vậy, phần phân tích mô tả thiết kế/yêu cầu, nhưng trạng thái mã hiện tại chưa hoàn chỉnh để chạy đủ chương trình.
