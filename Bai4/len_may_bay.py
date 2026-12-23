
"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = text.strip().upper()
    if len(seat) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text = seat[:-1]
    letter = seat[-1]
    if not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    group = name.strip().casefold()
    for index, item in enumerate(GROUPS):
        if group == item.casefold():
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if len(ticket) != 6 or not ticket.startswith("VJ") or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError("Hành khách đã check-in: " + ticket)
    rank = group_rank(group)
    group_name = GROUPS[rank]
    row, letter = parse_seat(seat)
    seat_name = str(row) + letter
    for passenger in passengers:
        if passenger[2] == seat_name:
            raise ValueError("Ghế " + seat_name + " đã có người")
    passengers.append([ticket, group_name, seat_name])
    return ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger[:] for passenger in passengers]
    for i in range(1, len(result)):
        key = result[i]
        key_rank = group_rank(key[1])
        key_row, key_letter = parse_seat(key[2])
        j = i - 1
        while j >= 0:
            current = result[j]
            current_rank = group_rank(current[1])
            current_row, current_letter = parse_seat(current[2])
            current_key = (current_rank, -current_row, current_letter)
            key_order = (key_rank, -key_row, key_letter)
            if current_key > key_order:
                result[j + 1] = result[j]
                j -= 1
            else:
                break
        result[j + 1] = key
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số khách phải từ 1 đến " + str(n))
    if k < 1 or k > n:
        raise ValueError("Số khách phải từ 1 đến " + str(n))
    ordered = boarding_order(passengers)
    selected = ordered[:k]
    ticket_codes = [passenger[0] for passenger in selected]
    for ticket in ticket_codes:
        for passenger in passengers:
            if passenger[0] == ticket:
                passengers.remove(passenger)
                break
    return ticket_codes
