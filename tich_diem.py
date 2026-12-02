"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau.
Ba hàm tính toán được viết bằng đệ quy, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tính tổng điểm bằng đệ quy."""
    # Trường hợp cơ sở: danh sách rỗng không có điểm.
    if not bills:
        return 0

    # Lấy điểm hóa đơn đầu và cộng với điểm của phần còn lại.
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng bằng đệ quy."""
    # Trường hợp cơ sở: không còn hóa đơn để đếm.
    if not bills:
        return 0

    # Đếm hóa đơn đầu nếu đạt ngưỡng, rồi xử lý phần còn lại.
    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy; danh sách rỗng trả None."""
    # Trường hợp cơ sở: không có hóa đơn.
    if not bills:
        return None

    # Trường hợp cơ sở: chỉ còn một hóa đơn.
    if len(bills) == 1:
        return bills[0]

    # So sánh phần tử đầu với hóa đơn lớn nhất của phần còn lại.
    largest_rest = largest(bills[1:])
    if bills[0] > largest_rest:
        return bills[0]
    return largest_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn hợp lệ vào cuối lịch sử và trả về số tiền."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"

    # Chỉ chấp nhận chuỗi gồm các chữ số, cho phép khoảng trắng hai đầu.
    if not isinstance(amount_text, str):
        raise ValueError(error_message)

    cleaned_text = amount_text.strip()
    if not cleaned_text.isdigit():
        raise ValueError(error_message)

    amount = int(cleaned_text)
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)

    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
