"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = str(text).strip()

    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour_text = time_text[:2]
    minute_text = time_text[3:]

    if not (hour_text.isdigit() and minute_text.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(hour_text)
    minute = int(minute_text)

    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    deptrai = next(
        (show for show in shows if code.upper().strip() == show[0].upper()), None
    )

    if deptrai is None:
        raise ValueError(f"Không có suất {code}")

    return deptrai


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = str(code).strip().upper()
    film = str(film).strip()

    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    if not film:
        raise ValueError("Tên phim không được để trống")

    time_text = check_time(time_text)

    seats_text = str(seats_text).strip()

    if not seats_text.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    seats = int(seats_text)

    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])

    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = [show.copy() for show in shows]

    if mode not in ("gio", "ghe"):
        raise ValueError("Chế độ sắp xếp không hợp lệ")

    def should_swap(a, b):
        """Kiểm tra a có cần đứng sau b hay không."""

        if mode == "gio":
            if a[2] != b[2]:
                return a[2] > b[2]

        else:
            if a[3] != b[3]:
                return a[3] < b[3]

        return a[0].upper() > b[0].upper()

    n = len(result)
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1

        for j in range(n - 1 - i):
            if should_swap(result[j], result[j + 1]):
                result[j], result[j + 1] = (result[j + 1], result[j])
                swapped = True

        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    code = str(code).strip().upper()

    if not str(qty_text).strip().isdigit():
        raise ValueError("Số vé phải từ 1 đến 10")

    qty = int(str(qty_text).strip())

    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    show = find_show(shows, code)

    if qty > show[3]:
        raise ValueError(f"Suất {code} chỉ còn {show[3]} ghế")

    show[3] -= qty

    return show[3]
