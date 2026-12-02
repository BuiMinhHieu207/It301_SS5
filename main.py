"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee."""
from tich_diem import (
    make_bills,
    money,
    total_points,
    count_big,
    largest,
    add_bill,
    tier,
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
    """In lịch sử hóa đơn, tổng điểm và hạng thẻ."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    # Chức năng hiển thị được phép dùng vòng lặp để đánh số từng hóa đơn.
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_menu(bills):
    """Nhập và thêm một hóa đơn; dữ liệu sai được báo lỗi rồi quay lại menu."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        amount = add_bill(bills, amount_text)
        points = total_points(bills)
        print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def count_menu(bills):
    """Nhập ngưỡng hợp lệ và đếm hóa đơn đạt ngưỡng."""
    threshold_text = input("Ngưỡng (đồng): ").strip()

    if not threshold_text.isdigit() or int(threshold_text) <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    threshold = int(threshold_text)
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Chạy menu đến khi người dùng chọn thoát."""
    bills = make_bills()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu luồng nhập đã đóng.
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            add_menu(bills)
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            largest_bill = largest(bills)
            if largest_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(largest_bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
