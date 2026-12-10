"""Module quản lý thông báo đơn hàng Tiki bằng danh sách liên kết đơn."""


class Node:
    """Một node trong danh sách liên kết đơn lưu nội dung thông báo."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def parse_count(raw_text):
    """Chuyển chuỗi đầu vào thành số nguyên dương; trả về None nếu không hợp lệ."""
    if raw_text is None:
        return None
    cleaned = raw_text.strip()
    if not cleaned.isdigit():
        return None
    value = int(cleaned)
    return value if value >= 1 else None


class NoticeFeed:
    """Danh sách liên kết đơn lưu thông báo mới nhất ở đầu (vị trí 1)."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, text):
        """Thêm thông báo vào đầu danh sách trong O(1), không duyệt danh sách."""
        new_node = Node(text, self.head)  # trỏ next của node mới tới head hiện tại
        self.head = new_node               # cập nhật head thành node mới
        self.size += 1

    def latest(self, k):
        """Trả về list tối đa k thông báo mới nhất (từ head đi theo next)."""
        if k <= 0 or self.head is None:
            return []

        result = []
        current = self.head
        count = 0
        while current is not None and count < k:
            result.append(current.value)
            current = current.next
            count += 1
        return result

    def get_at(self, position):
        """Trả về thông báo ở vị trí thứ position (đếm từ 1), hoặc None nếu ngoài 1..size."""
        if position < 1 or position > self.size or self.head is None:
            return None

        current = self.head
        steps = position - 1
        for _ in range(steps):
            current = current.next
        return current.value


def make_feed():
    """Tạo bảng thông báo mẫu gồm 5 thông báo (mới nhất đứng đầu)."""
    feed = NoticeFeed()
    sample_notices = [
        "TK1001 đã xác nhận",
        "TK1001 đang giao",
        "TK1002 đã xác nhận",
        "TK1001 đã giao",
        "TK1003 đã xác nhận",
    ]
    for notice in sample_notices:
        feed.add_first(notice)
    return feed