# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Chuỗi `choice` (`str`) | Thực thi chức năng tương ứng `1..5` | Nhập ngoài `1..5` (rỗng, chữ, số âm/lớn hơn 5): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem `k` thông báo mới nhất | Chuỗi `k_text` (`str` biểu diễn số nguyên dương) | Danh sách đánh số từ `1` đến `min(k, size)`: `<stt>. <nội dung>` | - `k` không phải số nguyên dương (`0`, số âm, chữ, rỗng): `Lỗi: Số thông báo phải là số nguyên dương`<br>- `k > size`: in toàn bộ `size` thông báo hiện có<br>- Bảng rỗng (`size == 0`): `Không có thông báo nào.` |
| 2. Thêm thông báo | Chuỗi `text` (`str`) | `Đã thêm. Có <size> thông báo.` (đã cắt khoảng trắng 2 đầu) | Chuỗi chỉ toàn khoảng trắng, rỗng, hoặc sau khi `strip()` có độ dài `> 60` ký tự: `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| 3. Xem thông báo theo thứ tự | Chuỗi `i_text` (`str` biểu diễn số nguyên trong `1..size`) | Nội dung thông báo tại vị trí thứ `i` (với `1` là mới nhất ở `head`) | Nhập `0`, số âm, chữ, rỗng hoặc `> size` (kể cả khi bảng rỗng `size == 0`): `Lỗi: Thứ tự phải từ 1 đến <size>` |
| 4. Đo so sánh với list | Chuỗi lựa chọn menu phụ `1` hoặc `2` (`str`) | Bảng gồm dòng tiêu đề `n \| list (ms) \| danh sách liên kết (ms)` và 3 dòng kết quả đo theo từng kích thước `n` | Nhập lựa chọn menu phụ khác `1` và `2`: `Lựa chọn không hợp lệ.` và quay lại menu chính |
| 5. Thoát | Chuỗi `"5"` (`str`) | `Cảm ơn bạn đã mua sắm trên Tiki!` và kết thúc chương trình | Không có |

## 2. Luồng chương trình

```text
BẮT ĐẦU
  Khởi tạo feed = make_feed() (danh sách liên kết đơn gồm 5 thông báo mẫu, mới nhất ở head)
  LẶP VÔ HẠN:
    Hiển thị menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    NẾU choice == "1":
      Đọc k_text
      THỬ gọi latest(feed, k_text):
        Kiểm tra k là số nguyên dương >= 1 (sai -> ném ValueError)
        Duyệt từ head tối đa k node, gom giá trị vào list kết quả
        In từng dòng "<idx>. <nội dung>"
      NẾU ValueError as e: In "Lỗi: " + str(e)

    NẾU choice == "2":
      Đọc text
      THỬ gọi push(feed, text):
        cleaned = text.strip()
        Nếu len(cleaned) < 1 hoặc > 60 -> ném ValueError
        Tạo Node(cleaned, feed.head), gán feed.head = node mới, tăng feed.size
        In "Đã thêm. Có <feed.size> thông báo."
      NẾU ValueError as e: In "Lỗi: " + str(e)

    NẾU choice == "3":
      Đọc i_text
      THỬ gọi notice_at(feed, i_text):
        Kiểm tra i là số nguyên trong [1, feed.size] (sai -> ném ValueError)
        Duyệt i - 1 bước từ head để lấy giá trị tại chỉ số i - 1
        In nội dung thông báo
      NẾU ValueError as e: In "Lỗi: " + str(e)

    NẾU choice == "4":
      In menu phụ (1. Thêm vào đầu, 2. Đọc theo vị trí)
      Đọc sub_choice
      Nếu sub_choice == "1": chạy bench_front((10000, 20000, 40000)) và in bảng
      Nếu sub_choice == "2": chạy bench_index((2000, 4000, 8000)) và in bảng
      Ngược lại: In "Lựa chọn không hợp lệ."

    NẾU choice == "5":
      In "Cảm ơn bạn đã mua sắm trên Tiki!"
      THOÁT VÒNG LẶP

    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
