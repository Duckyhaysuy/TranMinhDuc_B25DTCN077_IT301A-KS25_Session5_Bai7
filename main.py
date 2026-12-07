import timeit

import doi_tien

MENU = """
===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====
1. Phương án ít tờ nhất
2. Số cách đổi
3. Lịch sử đổi trong phiên
4. Đo so sánh hai giải pháp
5. Thoát"""


def read_amount():
    text = input("Số tiền đổi (đồng): ")
    try:
        return doi_tien.parse_amount(text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return None


def do_fewest_notes(history):
    amount = read_amount()
    if amount is None:
        return
    line = doi_tien.format_notes(doi_tien.fewest_notes(amount))
    print(line)
    history.append(f"{doi_tien.format_money(amount)} -> {line}")


def do_count_ways():
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    amount = read_amount()
    if amount is None:
        return
    if choice == "1":
        ways = doi_tien.count_ways_v1(amount)
    else:
        ways = doi_tien.count_ways_v2(amount)
    print(f"Có {doi_tien.format_count(ways)} cách đổi {doi_tien.format_money(amount)}.")


def show_history(history):
    if not history:
        print("Chưa có lượt đổi nào.")
        return
    for index, line in enumerate(history, 1):
        print(f"{index}. {line}")


def run_benchmark():
    print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for amount in (500000, 1000000, 1500000):
        time_v1 = timeit.timeit(lambda: doi_tien.count_ways_v1(amount), number=3) / 3 * 1000
        time_v2 = timeit.timeit(lambda: doi_tien.count_ways_v2(amount), number=100) / 100 * 1000
        print(f"{doi_tien.format_money(amount)} | {time_v1:.2f} | {time_v2:.3f}")


def main():
    history = []
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                do_fewest_notes(history)
            elif choice == "2":
                do_count_ways()
            elif choice == "3":
                show_history(history)
            elif choice == "4":
                run_benchmark()
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
