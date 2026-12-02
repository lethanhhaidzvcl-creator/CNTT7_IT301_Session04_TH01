"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee."""
from tich_diem import (
    make_bills, money, total_points, count_big,
    largest, add_bill, tier
)


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị lịch sử hóa đơn và tổng điểm."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    # In từng hóa đơn theo đúng thứ tự cũ trước, mới sau.
    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {money(bill)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Nhập ngưỡng và đếm hóa đơn đạt ngưỡng."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    try:
        if not threshold_text or not threshold_text.isdecimal():
            raise ValueError
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
    except (ValueError, TypeError):
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amount_text = input("Số tiền hóa đơn (đồng): ")
            try:
                amount = add_bill(bills, amount_text)
                points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            bill = largest(bills)
            if bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
