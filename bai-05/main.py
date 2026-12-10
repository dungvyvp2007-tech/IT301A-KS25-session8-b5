"""CLI tương tác cho Tiki Order Notices."""

import time

from thong_bao import NoticeFeed, make_feed, parse_count

MIN_CONTENT_LEN = 1
MAX_CONTENT_LEN = 60
SAMPLE_READ_COUNT = 200


def print_main_menu():
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def print_benchmark_menu():
    print("--- Đo so sánh với list ---")
    print("1. Thêm n phần tử vào đầu (n = 10000, 20000, 40000)")
    print("2. Đọc 200 vị trí rải đều (n = 2000, 4000, 8000)")


def measure_prepend(sizes):
    """Đo thời gian (ms) thêm n phần tử vào đầu trên list và danh sách liên kết."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n in sizes:
        py_list = []
        start_list = time.perf_counter()
        for idx in range(n):
            py_list.insert(0, f"TB-{idx}")
        list_ms = (time.perf_counter() - start_list) * 1000

        feed = NoticeFeed()
        start_ll = time.perf_counter()
        for idx in range(n):
            feed.add_first(f"TB-{idx}")
        ll_ms = (time.perf_counter() - start_ll) * 1000

        print(f"{n} | {list_ms:.2f} | {ll_ms:.2f}")


def measure_random_reads(sizes):
    """Dựng dữ liệu trước rồi đo thời gian (ms) đọc 200 vị trí rải đều."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n in sizes:
        # Dựng dữ liệu nằm ngoài phần tính giờ (Bẫy 3)
        py_list = [f"TB-{idx}" for idx in range(n)]
        feed = NoticeFeed()
        for idx in range(n):
            feed.add_first(f"TB-{idx}")

        positions = [
            1 + (idx * (n - 1)) // max(1, SAMPLE_READ_COUNT - 1)
            for idx in range(SAMPLE_READ_COUNT)
        ]

        start_list = time.perf_counter()
        for pos in positions:
            _ = py_list[pos - 1]
        list_ms = (time.perf_counter() - start_list) * 1000

        start_ll = time.perf_counter()
        for pos in positions:
            _ = feed.get_at(pos)
        ll_ms = (time.perf_counter() - start_ll) * 1000

        print(f"{n} | {list_ms:.2f} | {ll_ms:.2f}")


def handle_latest(feed):
    raw_k = input("Số thông báo: ")
    k = parse_count(raw_k)
    if k is None:
        print("Số thông báo phải là số nguyên dương.")
        return

    notices = feed.latest(k)
    if not notices:
        print("Chưa có thông báo nào.")
        return

    for idx, item in enumerate(notices, start=1):
        print(f"{idx}. {item}")


def handle_add(feed):
    content = input("Nội dung: ").strip()
    if len(content) < MIN_CONTENT_LEN or len(content) > MAX_CONTENT_LEN:
        print("Nội dung thông báo phải từ 1 đến 60 ký tự.")
        return

    feed.add_first(content)
    print(f"Đã thêm. Có {feed.size} thông báo.")


def handle_get_at(feed):
    raw_idx = input("Thứ tự: ")
    idx = parse_count(raw_idx)
    if idx is None or idx > feed.size:
        print(f"Thứ tự phải nằm trong khoảng 1..{feed.size}.")
        return

    notice = feed.get_at(idx)
    if notice is not None:
        print(notice)


def handle_benchmark():
    print_benchmark_menu()
    choice = input("Chọn phép đo (1-2): ").strip()
    if choice == "1":
        measure_prepend([10000, 20000, 40000])
    elif choice == "2":
        measure_random_reads([2000, 4000, 8000])
    else:
        print("Lựa chọn không hợp lệ.")


def run():
    feed = make_feed()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_latest(feed)
        elif choice == "2":
            handle_add(feed)
        elif choice == "3":
            handle_get_at(feed)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    run()