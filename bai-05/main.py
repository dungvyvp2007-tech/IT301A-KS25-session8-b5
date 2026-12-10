"""Chương trình CLI cho Tiki Order Notices CLI."""

from __future__ import annotations

from thong_bao import (
    NoticeFeed,
    benchmark_prepend,
    benchmark_read_evenly_spaced,
    is_valid_notice_text,
    make_feed,
    parse_count,
)


def print_main_menu() -> None:
    """In menu chính của ứng dụng."""
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def _print_benchmark_table(rows: list[tuple[int, float, float]]) -> None:
    """In bảng kết quả đo theo đúng định dạng yêu cầu."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, list_ms, ll_ms in rows:
        print(f"{n} | {list_ms:.2f} | {ll_ms:.2f}")


def handle_benchmark_submenu() -> None:
    """Xử lý menu phụ của chức năng đo so sánh với list."""
    print("1. Thêm n phần tử vào đầu (n = 10000, 20000, 40000)")
    print("2. Đọc 200 vị trí rải đều (n = 2000, 4000, 8000)")
    sub_choice = input("Chọn chế độ đo (1-2): ").strip()

    if sub_choice == "1":
        rows = benchmark_prepend((10000, 20000, 40000))
        _print_benchmark_table(rows)
    elif sub_choice == "2":
        rows = benchmark_read_evenly_spaced((2000, 4000, 8000), sample_count=200)
        _print_benchmark_table(rows)
    else:
        print("Lựa chọn menu phụ không hợp lệ.")


def run_cli(feed: NoticeFeed | None = None) -> None:
    """Chạy vòng lặp chính của CLI."""
    current_feed = feed if feed is not None else make_feed()
    first_iteration = True

    while True:
        if first_iteration:
            print_main_menu()
            first_iteration = False
        else:
            print()
            print("[menu chính]")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            raw_k = input("Số thông báo: ")
            k = parse_count(raw_k)
            if k is None:
                print("Số thông báo không hợp lệ. Vui lòng nhập số nguyên dương.")
                continue
            notices = current_feed.latest(k)
            for idx, msg in enumerate(notices, start=1):
                print(f"{idx}. {msg}")

        elif choice == "2":
            content = input("Nội dung: ")
            if not is_valid_notice_text(content):
                print("Nội dung không hợp lệ (độ dài phải từ 1 đến 60 ký tự).")
                continue
            current_feed.add_first(content)
            print(f"Đã thêm. Có {current_feed.size} thông báo.")

        elif choice == "3":
            raw_pos = input("Thứ tự: ").strip()
            try:
                pos = int(raw_pos)
            except ValueError:
                print(
                    f"Thứ tự không hợp lệ. Vui lòng nhập số từ 1 đến {current_feed.size}."
                )
                continue

            item = current_feed.get_at(pos)
            if item is None:
                print(
                    f"Thứ tự ngoài phạm vi (1..{current_feed.size})."
                )
                continue
            print(item)

        elif choice == "4":
            handle_benchmark_submenu()

        elif choice == "5":
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    run_cli()
