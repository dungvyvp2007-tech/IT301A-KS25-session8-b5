"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def print_bench_table(rows):
    """In bảng kết quả đo hiệu năng."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, list_ms, linked_ms in rows:
        print(f"{n} | {list_ms:.2f} | {linked_ms:.2f}")


def handle_benchmark():
    """Hiển thị menu phụ và chạy phép đo hiệu năng tương ứng."""
    print("1. Thêm vào đầu")
    print("2. Đọc theo vị trí")
    sub_choice = input("Chọn phép đo (1-2): ").strip()
    if sub_choice == "1":
        print_bench_table(bench_front(FRONT_SIZES))
    elif sub_choice == "2":
        print_bench_table(bench_index(INDEX_SIZES))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            k_text = input("Số thông báo: ")
            try:
                notices = latest(feed, k_text)
                if not notices:
                    print("Không có thông báo nào.")
                else:
                    for idx, notice in enumerate(notices, start=1):
                        print(f"{idx}. {notice}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            text = input("Nội dung: ")
            try:
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            i_text = input("Thứ tự: ")
            try:
                print(notice_at(feed, i_text))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
