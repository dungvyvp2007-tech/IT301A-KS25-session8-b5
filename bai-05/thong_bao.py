"""Module nghiệp vụ cho Tiki Order Notices CLI."""

from __future__ import annotations

import time
from typing import Callable


class Node:
    """Nút trong danh sách liên kết đơn lưu một thông báo."""

    def __init__(self, message: str, next_node: Node | None = None) -> None:
        self.message = message
        self.next = next_node


def parse_count(raw_value: str) -> int | None:
    """Chuyển chuỗi đầu vào thành số nguyên dương; trả về None nếu không hợp lệ."""
    cleaned = raw_value.strip()
    if not cleaned:
        return None
    try:
        value = int(cleaned)
    except ValueError:
        return None
    if value <= 0:
        return None
    return value


class NoticeFeed:
    """Danh sách thông báo đơn hàng cài đặt bằng danh sách liên kết đơn."""

    def __init__(self) -> None:
        self.head: Node | None = None
        self.size: int = 0

    def add_first(self, message: str) -> None:
        """Thêm thông báo mới vào đầu danh sách trong O(1), không duyệt danh sách."""
        new_node = Node(message, self.head)
        self.head = new_node
        self.size += 1

    def latest(self, k: int) -> list[str]:
        """Trả về tối đa k thông báo mới nhất (từ head đi tới)."""
        if k <= 0 or self.head is None or self.size == 0:
            return []
        limit = min(k, self.size)
        result: list[str] = []
        current: Node | None = self.head
        count = 0
        while current is not None and count < limit:
            result.append(current.message)
            current = current.next
            count += 1
        return result

    def get_at(self, index_1_based: int) -> str | None:
        """Lấy thông báo tại vị trí thứ i (1 là mới nhất ở head, size là cũ nhất)."""
        if index_1_based < 1 or index_1_based > self.size or self.head is None:
            return None
        current: Node | None = self.head
        steps_needed = index_1_based - 1
        for _ in range(steps_needed):
            if current is None:
                return None
            current = current.next
        return current.message if current is not None else None


def make_feed() -> NoticeFeed:
    """Tạo bảng thông báo mẫu gồm 5 thông báo (mới nhất đứng đầu)."""
    feed = NoticeFeed()
    # Thêm từ cũ nhất (5) đến mới nhất (1) để head là thông báo thứ 1
    initial_oldest_to_newest = [
        "TK1001 đã xác nhận",
        "TK1001 đang giao",
        "TK1002 đã xác nhận",
        "TK1001 đã giao",
        "TK1003 đã xác nhận",
    ]
    for msg in initial_oldest_to_newest:
        feed.add_first(msg)
    return feed


def is_valid_notice_text(text: str) -> bool:
    """Kiểm tra nội dung thông báo có độ dài hợp lệ từ 1 đến 60 ký tự."""
    return 1 <= len(text) <= 60


def _build_linked_list_n(n: int) -> NoticeFeed:
    """Dựng sẵn NoticeFeed gồm n phần tử (ngoài phần đo thời gian đọc)."""
    feed = NoticeFeed()
    for i in range(n):
        feed.add_first(f"TB-{i}")
    return feed


def _measure_elapsed_ms(fn: Callable[[], None]) -> float:
    """Đo thời gian thực thi của hàm fn theo đơn vị mili-giây (ms)."""
    start = time.perf_counter()
    fn()
    end = time.perf_counter()
    return (end - start) * 1000.0


def benchmark_prepend(sizes: tuple[int, ...] = (10000, 20000, 40000)) -> list[tuple[int, float, float]]:
    """Đo thời gian thêm n phần tử vào đầu trên list và danh sách liên kết đơn."""
    rows: list[tuple[int, float, float]] = []
    for n in sizes:
        py_list: list[str] = []

        def run_list_prepend() -> None:
            for i in range(n):
                py_list.insert(0, f"TB-{i}")

        feed = NoticeFeed()

        def run_ll_prepend() -> None:
            for i in range(n):
                feed.add_first(f"TB-{i}")

        list_ms = _measure_elapsed_ms(run_list_prepend)
        ll_ms = _measure_elapsed_ms(run_ll_prepend)
        rows.append((n, list_ms, ll_ms))
    return rows


def benchmark_read_evenly_spaced(
    sizes: tuple[int, ...] = (2000, 4000, 8000),
    sample_count: int = 200,
) -> list[tuple[int, float, float]]:
    """Đo thời gian đọc sample_count vị trí rải đều; dựng dữ liệu trước khi bấm giờ."""
    rows: list[tuple[int, float, float]] = []
    for n in sizes:
        # Dựng dữ liệu sẵn ngoài vùng tính giờ (Bẫy 3)
        py_list = [f"TB-{i}" for i in range(n)]
        feed = _build_linked_list_n(n)

        # Các vị trí 1-based rải đều trong 1..n
        positions_1_based = [
            min(n, max(1, (j * n) // sample_count + 1)) for j in range(sample_count)
        ]

        def run_list_read() -> None:
            for pos in positions_1_based:
                _ = py_list[pos - 1]

        def run_ll_read() -> None:
            for pos in positions_1_based:
                _ = feed.get_at(pos)

        list_ms = _measure_elapsed_ms(run_list_read)
        ll_ms = _measure_elapsed_ms(run_ll_read)
        rows.append((n, list_ms, ll_ms))
    return rows
