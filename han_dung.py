"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    cleaned = text.strip()
    parts = cleaned.split("-")
    if len(parts) != 3:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year_str, month_str, day_str = parts
    if not (len(year_str) == 4 and len(month_str) == 2 and len(day_str) == 2):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    if not (year_str.isdigit() and month_str.isdigit() and day_str.isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year = int(year_str)
    month = int(month_str)
    day = int(day_str)

    if not (2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    return cleaned


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    clean_code = code.strip().upper()
    if not clean_code:
        raise ValueError("Mã lô không được để trống")

    clean_drug = drug.strip()
    if not clean_drug:
        raise ValueError("Tên thuốc không được để trống")

    clean_date = check_date(date_text)

    for existing_lot in lots:
        if existing_lot[0].strip().upper() == clean_code:
            raise ValueError(f"Mã lô đã có: {clean_code}")

    lots.append([clean_code, clean_drug, clean_date])
    return clean_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    sorted_lots = [lot[:] for lot in lots]

    for i in range(1, len(sorted_lots)):
        current_lot = sorted_lots[i]
        current_key = (current_lot[2], current_lot[0])
        j = i - 1

        while j >= 0 and (sorted_lots[j][2], sorted_lots[j][0]) > current_key:
            sorted_lots[j + 1] = sorted_lots[j]
            j -= 1

        sorted_lots[j + 1] = current_lot

    return sorted_lots


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")

    ordered_lots = sort_by_expiry(lots)
    target_lot = ordered_lots[0]

    for idx, lot in enumerate(lots):
        if lot == target_lot:
            return lots.pop(idx)

    return lots.pop(0)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    expired_lots = [lot[:] for lot in lots if lot[2] < today]
    return sort_by_expiry(expired_lots)
