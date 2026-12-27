"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    cleaned = " ".join(text.split()).lower()
    for tier in TIERS:
        if tier.lower() == cleaned:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: %s" % ", ".join(TIERS))


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    # 1. Dạng mã
    code = code.strip().upper()
    if not (len(code) == 6 and code[:2] == "VN" and code[2:].isdecimal()):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    # 2. Trùng mã
    for passenger in waitlist:
        if passenger[0] == code:
            raise ValueError("Hành khách đã trong danh sách chờ: %s" % code)

    # 3. Tên
    name = " ".join(name.split())
    if not name:
        raise ValueError("Tên hành khách không được để trống")

    # 4. Hạng thẻ
    tier = check_tier(tier_text)

    # 5. Điểm
    points_text = points_text.strip()
    if not points_text.isdecimal() or int(points_text) > 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    # 6. Giờ check-in
    time = time_text.strip()
    if not (len(time) == 5 and time[2] == ":" and time[:2].isdecimal() and time[3:].isdecimal()
            and int(time[:2]) <= 23 and int(time[3:]) <= 59):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((code, name, tier, int(points_text), time))
    return code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    # p = (mã, tên, hạng, điểm, giờ); đổi dấu điểm để điểm cao đứng trước
    return sorted(waitlist, key=lambda p: (TIER_RANK[p[2]], -p[3], p[4], p[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    seats_text = seats_text.strip()
    if not seats_text.isdecimal() or not 1 <= int(seats_text) <= len(waitlist):
        raise ValueError("Số ghế phải từ 1 đến %d" % len(waitlist))

    chosen = priority_list(waitlist)[:int(seats_text)]
    chosen_codes = {p[0] for p in chosen}
    # Gán vào waitlist[:] để sửa chính list gốc, người còn lại giữ thứ tự đăng ký
    waitlist[:] = [p for p in waitlist if p[0] not in chosen_codes]
    return chosen
