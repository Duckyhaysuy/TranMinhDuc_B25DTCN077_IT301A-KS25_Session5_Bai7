import ast
import inspect
import os
import subprocess
import sys
import time

import doi_tien


def test_1_amount_validation_and_format():
    assert doi_tien.format_money(1780000) == "1.780.000đ"
    assert doi_tien.parse_amount("500000") == 500000
    for bad in ("abc", "50001", "5000", "3000001", "3000010", "3100000", "", "  "):
        try:
            doi_tien.parse_amount(bad)
            raise AssertionError("Expected ValueError")
        except ValueError as err:
            assert str(err) == doi_tien.ERROR_AMOUNT


def test_2_fewest_notes():
    assert doi_tien.fewest_notes(1780000) == [
        (500000, 3),
        (200000, 1),
        (50000, 1),
        (20000, 1),
        (10000, 1),
    ]
    assert doi_tien.format_notes([]) == "Đổi: "
    assert doi_tien.format_notes([(500000, 1), (10000, 0)]) == "Đổi: 1 tờ 500.000đ"


def test_3_count_edge_cases():
    assert doi_tien.count_ways_v1(10000) == 1
    assert doi_tien.count_ways_v1(20000) == 2
    assert doi_tien.count_ways_v1(30000) == 2
    assert doi_tien.count_ways_v2(10000) == 1
    assert doi_tien.count_ways_v2(20000) == 2
    assert doi_tien.count_ways_v2(30000) == 2
    assert doi_tien.count_ways_v1(500000) == 451


def test_4_same_results_and_large_amount():
    start = time.perf_counter()
    ways_v2 = doi_tien.count_ways_v2(3000000)
    elapsed = time.perf_counter() - start
    assert ways_v2 == 393119
    assert elapsed < 1.0
    assert doi_tien.count_ways_v2(1500000) == doi_tien.count_ways_v1(1500000)


def test_5_recursion_constraints():
    tree = ast.parse(inspect.getsource(doi_tien.fewest_notes))
    assert not any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(tree))
    assert any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == "fewest_notes"
        for node in ast.walk(tree)
    )

    tree = ast.parse(inspect.getsource(doi_tien.count_ways_v1))
    assert not any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(tree))
    assert any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == "count_ways_v1"
        for node in ast.walk(tree)
    )


def test_6_benchmark():
    for amount in (500000, 1000000, 1500000):
        start = time.perf_counter()
        way_v1 = doi_tien.count_ways_v1(amount)
        time_v1 = time.perf_counter() - start
        start = time.perf_counter()
        way_v2 = doi_tien.count_ways_v2(amount)
        time_v2 = time.perf_counter() - start
        assert way_v1 == way_v2
        assert time_v1 >= 0 and time_v2 >= 0
    assert doi_tien.count_ways_v2(3000000) < 1000000


def test_7_cli_end_to_end():
    inputs = "\n".join([
        "3",
        "9",
        "1",
        "1780000",
        "1",
        "abc",
        "2",
        "3",
        "500000",
        "2",
        "1",
        "500000",
        "2",
        "2",
        "3000000",
        "4",
        "5",
    ]) + "\n"

    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    main_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
    proc = subprocess.run(
        [sys.executable, main_path],
        input=inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env,
        timeout=30,
    )
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout

    expected_snippets = [
        "===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====",
        "Chưa có lượt đổi nào.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đổi: 3 tờ 500.000đ, 1 tờ 200.000đ, 1 tờ 50.000đ, 1 tờ 20.000đ, 1 tờ 10.000đ",
        "Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ.",
        "Lựa chọn không hợp lệ.",
        "Có 451 cách đổi 500.000đ.",
        "Có 393.119 cách đổi 3.000.000đ.",
        "số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)",
        "[menu chính]" if False else "Tạm biệt!",
    ]
    for snippet in expected_snippets:
        assert snippet in out, f"Missing expected output: {snippet}"


def main():
    tests = [
        ("Mục 1: Kiểm tra số tiền và định dạng", test_1_amount_validation_and_format),
        ("Mục 2: Phương án ít tờ nhất", test_2_fewest_notes),
        ("Mục 3: Trường hợp đếm số cách cơ sở", test_3_count_edge_cases),
        ("Mục 4: Hai giải pháp bằng nhau và số lớn", test_4_same_results_and_large_amount),
        ("Mục 5: Ràng buộc đệ quy", test_5_recursion_constraints),
        ("Mục 6: Đo thời gian hai giải pháp", test_6_benchmark),
        ("Mục 7: Chạy thử toàn bộ CLI main.py", test_7_cli_end_to_end),
    ]
    for label, fn in tests:
        fn()
        print(f"ĐẠT - {label}")
    print("Hoàn thành: Đạt cả 7/7 mục.")


if __name__ == "__main__":
    main()
