"""Nghiệp vụ thẻ thành viên Highlands Coffee.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau.
Ba hàm tính toán sử dụng đệ quy, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. Định dạng số tiền, ví dụ 120000 thành 120.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tính tổng điểm bằng đệ quy."""
    # Trường hợp cơ sở: không còn hóa đơn.
    if not bills:
        return 0
    # Lấy điểm hóa đơn đầu rồi cộng điểm của phần còn lại.
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng bằng đệ quy."""
    # Trường hợp cơ sở: danh sách rỗng thì không có hóa đơn nào.
    if not bills:
        return 0
    # Đếm hóa đơn đầu nếu đạt ngưỡng, rồi xử lý phần còn lại.
    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy; danh sách rỗng trả về None."""
    # Trường hợp cơ sở: danh sách rỗng.
    if not bills:
        return None
    # Trường hợp cơ sở: chỉ còn một hóa đơn.
    if len(bills) == 1:
        return bills[0]
    # Tìm lớn nhất trong phần còn lại rồi so sánh với phần tử đầu.
    rest_largest = largest(bills[1:])
    if bills[0] > rest_largest:
        return bills[0]
    return rest_largest


def add_bill(bills, amount_text):
    """Kiểm tra và thêm hóa đơn vào cuối lịch sử."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        text = str(amount_text).strip()
        if not text or not text.isdecimal():
            raise ValueError
        amount = int(text)
    except (ValueError, TypeError):
        raise ValueError(error_message)
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Xếp hạng thẻ theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
