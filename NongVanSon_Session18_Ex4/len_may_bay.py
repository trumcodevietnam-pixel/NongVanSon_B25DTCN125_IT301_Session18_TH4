"""Thứ tự lên máy bay của Vietjet Air."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = text.strip().upper()
    match = re.fullmatch(r"([0-9]+)([A-F])", seat)
    if match:
        row = int(match.group(1))
        if 1 <= row <= 40:
            return row, match.group(2)
    raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    name = name.strip().lower()
    for i in range(len(GROUPS)):
        if GROUPS[i].lower() == name:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    rank = group_rank(group)
    row, letter = parse_seat(seat)
    seat = str(row) + letter
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError("Hành khách đã check-in: " + ticket)
    for passenger in passengers:
        if passenger[2] == seat:
            raise ValueError("Ghế " + seat + " đã có người")
    passengers.append([ticket, GROUPS[rank], seat])
    return ticket


def passenger_key(passenger):
    # Hạng nhỏ trước, hàng lớn trước, chữ ghế nhỏ trước.
    row, letter = parse_seat(passenger[2])
    return group_rank(passenger[1]), -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = passengers[:]
    for i in range(1, len(result)):
        current = result[i]
        key = passenger_key(current)
        j = i - 1
        while j >= 0 and passenger_key(result[j]) > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    order = boarding_order(passengers)
    tickets = []
    for i in range(k):
        tickets.append(order[i][0])
    remaining = []
    for passenger in passengers:
        if passenger[0] not in tickets:
            remaining.append(passenger)
    passengers[:] = remaining
    return tickets
