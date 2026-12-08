# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy và xử lý |
|---|---|---|---|
| 1. Xem sao kê gần nhất | `k`: số nguyên không âm | In tối đa k giao dịch theo thứ tự mới nhất trước, dạng `mã | nội dung | +/-tiền` | k lớn hơn lịch sử: in toàn bộ. k = 0 hoặc lịch sử rỗng: không in giao dịch. k sai hoặc âm: báo lỗi và quay lại menu. |
| 2. Ghi giao dịch | Nội dung (chuỗi), số tiền (chuỗi biểu diễn số nguyên, cho phép dấu `+`/`-`) | Chuẩn hóa khoảng trắng nội dung, tự tạo mã kế tiếp, thêm `[mã, nội dung, số tiền]`; ví dụ `Đã ghi MB006: -45.000đ.` | Nội dung rỗng: `Nội dung không được để trống`. `0`, `-0`, số thực, chữ, chuỗi rỗng hoặc chỉ có dấu: `Số tiền phải là số nguyên khác 0 (âm là tiền ra)`. |
| 3. Quan sát dung lượng | n: số nguyên từ 1 đến 100 | In các cặp `(số phần tử, getsizeof)` tại thời điểm tạo list và mỗi lần dung lượng list đổi | n sai kiểu, nhỏ hơn 1 hoặc lớn hơn 100: `Số phần tử phải là số nguyên từ 1 đến 100`. Mốc phụ thuộc phiên bản Python và máy chạy. |
| 4. Đo hai cách | Không có; dùng n = 20.000, 40.000, 80.000 | In thời gian `statement_slow` và `latest_first` theo mili giây | Kết quả thời gian phụ thuộc máy và tải hệ thống; so xu hướng khi n tăng gấp đôi. |
| 5. Thoát | Lựa chọn 5 | In `Cảm ơn quý khách đã sử dụng MB Bank!` và dừng | Lựa chọn menu không hợp lệ được báo lỗi, chương trình tiếp tục chạy. |

Dữ liệu giao dịch có dạng `[mã, nội dung, số tiền]`; lịch sử lưu từ cũ đến mới. `latest_first` trả về list kết quả mới, không thay đổi lịch sử ban đầu. Các hàm nghiệp vụ không đọc bàn phím hay in màn hình; phần menu chịu trách nhiệm nhập liệu, hiển thị và bắt `ValueError`.

## 2. Luồng chương trình

1. Khởi tạo dữ liệu mẫu bằng `make_txs()`.
2. Lặp in menu chính và đọc lựa chọn.
3. Nếu chọn xem sao kê, kiểm tra k là số nguyên không âm, gọi `latest_first`, định dạng tiền bằng `money` và in các giao dịch.
4. Nếu chọn ghi giao dịch, đọc nội dung và số tiền, gọi `add_tx`; nếu dữ liệu không hợp lệ thì in `Lỗi: <thông báo>` và quay lại menu.
5. Nếu chọn quan sát dung lượng, kiểm tra n, gọi `capacity_steps`, in bảng các mốc.
6. Nếu chọn đo, gọi `benchmark` với ba kích thước đã cho và in bảng thời gian.
7. Nếu chọn thoát, in lời chào và kết thúc; lựa chọn sai báo lỗi nhưng không làm chương trình dừng.

Mã giả cho cách sao kê nhanh:

```text
kết_quả = danh sách rỗng
với i từ len(txs) - 1 lùi đến max(-1, len(txs) - k - 1):
    append txs[i] vào kết_quả
trả về kết_quả
```

## 3. `insert(0)` và đọc từ cuối

`statement_slow` thực hiện n lần chèn vào đầu. Mỗi lần chèn phải dịch các phần tử đang có sang phải. Tổng số phần tử dịch là `0 + 1 + ... + (n - 1) = n(n - 1) / 2`, do đó thời gian là O(n²). Cách đọc lịch sử từ cuối rồi `append` n giao dịch mất O(n); kết quả mới có kích thước n, nên bộ nhớ kết quả là O(n), ngoài ra chỉ dùng O(1) bộ nhớ phụ.

Đo trên Python 3.14.0, 64-bit Windows; mỗi ô là trung bình của 3 lần chạy, làm tròn 2 chữ số. Thời gian tuyệt đối thay đổi theo tải máy.

| n | insert(0) (ms) | Đọc từ cuối (ms) | Tỷ lệ so với n trước (insert / cuối) |
|---:|---:|---:|---:|
| 20.000 | 86.17 | 0.54 | — |
| 40.000 | 344.93 | 1.20 | 4.00× / 2.22× |
| 80.000 | 1394.12 | 3.26 | 4.04× / 2.72× |

Khi n gấp đôi, `insert(0)` tăng xấp xỉ 4 lần, phù hợp với O(n²). Cách đọc từ cuối tăng gần 2 lần, phù hợp với O(n); sai khác đến từ chi phí cấp phát và dao động đo.

## 4. Mốc dung lượng list (n = 40)

Đo bằng `sys.getsizeof` trên cùng Python 3.14.0 64-bit Windows. Cột tăng thêm là chênh lệch byte so với mốc trước.

| Số phần tử | getsizeof (byte) | Tăng thêm (byte) |
|---:|---:|---:|
| 0 | 56 | — |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

List Python giữ sẵn một vùng chứa lớn hơn số phần tử hiện có. Nhiều lần `append` chỉ đặt phần tử vào chỗ trống đã cấp phát nên thao tác thường có chi phí O(1). Khi vùng chứa đầy, Python cấp vùng lớn hơn và có thể chép các tham chiếu sang đó; lần tăng dung lượng này tốn O(n), nhưng dung lượng được mở rộng theo nấc nên việc chép không xảy ra ở mỗi lần thêm. Trải đều chi phí các lần mở rộng trên nhiều lần `append`, độ phức tạp khấu hao (amortized) của mỗi lần thêm vẫn là O(1).
