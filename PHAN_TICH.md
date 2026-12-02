# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp đặc biệt / dữ liệu sai |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không nhập; dùng list hóa đơn | In từng hóa đơn theo thứ tự, tổng điểm và hạng thẻ | List rỗng: in `Chưa có hóa đơn nào.`; hóa đơn dưới 10.000đ vẫn hiển thị và được 0 điểm |
| 2. Thêm hóa đơn | Số tiền dạng chuỗi từ bàn phím | Thêm vào cuối list; in số tiền vừa thêm và tổng điểm mới | Không phải số nguyên hoặc ngoài 1.000–5.000.000: in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; không thêm vào list |
| 3. Đếm hóa đơn lớn | Ngưỡng dạng chuỗi số nguyên dương | In số hóa đơn có tiền lớn hơn hoặc bằng ngưỡng | Không phải số nguyên dương: in `Lỗi: Ngưỡng phải là số nguyên dương`; ngưỡng bằng tiền hóa đơn vẫn được tính |
| 4. Hóa đơn lớn nhất | Không nhập; dùng list hóa đơn | In hóa đơn có số tiền lớn nhất | List rỗng: in `Chưa có hóa đơn nào.`; không dùng `max()` |
| 5. Thoát | Nhập lựa chọn `5` | In `Cảm ơn quý khách. Hẹn gặp lại!` và kết thúc | — |
| Menu sai | Lựa chọn dạng chuỗi | — | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiển thị menu lại |

## 2. Luồng chương trình

1. Gọi `make_bills()` để nhận bản sao lịch sử hóa đơn mẫu.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Nếu chọn `1`, gọi `show_history()` để in từng hóa đơn, tính tổng điểm bằng `total_points()` và xác định hạng bằng `tier()`.
4. Nếu chọn `2`, nhận số tiền, gọi `add_bill()` để kiểm tra. Nếu hợp lệ thì thêm vào cuối list, tính lại điểm và thông báo. Nếu sai thì in lỗi, không làm dừng chương trình.
5. Nếu chọn `3`, nhận ngưỡng, kiểm tra ngưỡng là số nguyên dương rồi gọi `count_big()`.
6. Nếu chọn `4`, gọi `largest()`. Nếu kết quả là `None` thì thông báo chưa có hóa đơn.
7. Nếu chọn `5`, in lời chào tạm biệt và kết thúc vòng lặp.
8. Với lựa chọn khác, in thông báo không hợp lệ rồi quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `total_points(bills)` | List rỗng trả về `0` | Lấy `bills[0] // 10000` cộng với `total_points(bills[1:])` | Mỗi lần gọi bỏ đi một phần tử; cuối cùng list rỗng |
| `count_big(bills, threshold)` | List rỗng trả về `0` | Cộng `1` nếu phần tử đầu `>= threshold`, sau đó gọi với `bills[1:]` | Mỗi lần gọi list ngắn đi một phần tử; cuối cùng list rỗng |
| `largest(bills)` | List rỗng trả về `None`; list có một phần tử trả về phần tử đó | Tìm số lớn nhất của phần còn lại, so sánh với phần tử đầu | Mỗi lần gọi bỏ một phần tử; cuối cùng còn một phần tử hoặc list rỗng |

### Chuỗi lời gọi của `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

Trong đó `45000 // 10000 = 4`, `120000 // 10000 = 12` và `59000 // 10000 = 5`.

## 4. Hội viên có 5.000 hóa đơn

Mỗi lần gọi đệ quy xử lý một hóa đơn và gọi tiếp với list ngắn hơn. Vì vậy, số tầng gọi hàm xấp xỉ số hóa đơn. Với 5.000 hóa đơn, chương trình có thể vượt giới hạn độ sâu đệ quy mặc định của Python (thường khoảng 1.000 tầng) và phát sinh lỗi `RecursionError`.

Để xử lý danh sách lớn trong chương trình thực tế, có thể dùng vòng lặp hoặc cách xử lý khác. Tuy nhiên, bài tập này yêu cầu luyện đệ quy nên ba hàm vẫn được viết theo cách đệ quy. Bộ kiểm tra đi kèm thử 500 hóa đơn, thấp hơn giới hạn mặc định thông thường.
