DENOMINATIONS = [500000, 200000, 100000, 50000, 20000, 10000]
MIN_AMOUNT = 10000
MAX_AMOUNT = 3000000
ERROR_AMOUNT = "Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ."


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_count(count):
    return f"{count:,}".replace(",", ".")


def parse_amount(text):
    try:
        amount = int(text.strip())
    except (AttributeError, ValueError):
        raise ValueError(ERROR_AMOUNT)
    if amount % MIN_AMOUNT != 0 or amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError(ERROR_AMOUNT)
    return amount


def fewest_notes(amount, denominations=DENOMINATIONS):
    # Đệ quy theo từng mệnh giá; mỗi bước lấy số tờ lớn nhất có thể.
    if not denominations:
        return []
    note_count = amount // denominations[0]
    rest = amount % denominations[0]
    notes = fewest_notes(rest, denominations[1:])
    if note_count == 0:
        return notes
    return [(denominations[0], note_count)] + notes


def format_notes(notes):
    parts = [f"{count} tờ {format_money(value)}" for value, count in notes if count > 0]
    return "Đổi: " + ", ".join(parts)


def count_ways_v1(amount, denominations=DENOMINATIONS):
    # Đệ quy thuần: dùng một tờ hoặc bỏ mệnh giá đang xét.
    if amount == 0:
        return 1
    if amount < 0 or not denominations:
        return 0
    use_one_more = count_ways_v1(amount - denominations[0], denominations)
    skip_denomination = count_ways_v1(amount, denominations[1:])
    return use_one_more + skip_denomination


def count_ways_v2(amount, denominations=DENOMINATIONS):
    units = amount // MIN_AMOUNT
    ways = [1] + [0] * units
    for value in denominations:
        step = value // MIN_AMOUNT
        for total in range(step, units + 1):
            ways[total] += ways[total - step]
    return ways[units]
