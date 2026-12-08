# don_thuoc.py - Các hàm nghiệp vụ không gọi input() hay print()

def make_orders() -> list[list]:
    """Dữ liệu mẫu 9 đơn theo đề bài (nếu file gốc đã có sẵn thì giữ nguyên)."""
    return [
        ["PC1001", "MOI", 150000],
        ["PC1002", "HUY", 220000],
        ["PC1003", "MOI", 95000],
        ["PC1003", "MOI", 95000],
        ["PC1004", "MOI", 310000],
        ["PC1005", "MOI", 180000],
        ["PC1005", "MOI", 180000],
        ["PC1005", "HUY", 180000],
        ["PC1006", "MOI", 75000],
    ]


def is_valid_order_code(code: str) -> bool:
    return isinstance(code, str) and len(code) == 6 and code[:2].upper() == "PC" and code[2:].isdigit()


def normalize_order_code(code: str) -> str:
    return code.strip().upper()


def is_valid_amount(amount: int) -> bool:
    return isinstance(amount, int) and not isinstance(amount, bool) and amount > 0


def compact(orders: list, keep_fn) -> tuple[int, int]:
    """Dồn các phần tử thỏa keep_fn lên đầu tại chỗ trong 1 lượt, trả về (số giữ, số lần gán)."""
    write_idx = 0
    assign_count = 0
    for read_idx in range(len(orders)):
        item = orders[read_idx]
        if keep_fn(item):
            orders[write_idx] = item
            assign_count += 1
            write_idx += 1
    return write_idx, assign_count


def drop_cancelled(orders: list) -> int:
    """Bỏ đơn có trạng thái 'HUY' tại chỗ, giữ thứ tự đơn 'MOI', trả về số đơn đã bỏ."""
    before_count = len(orders)
    kept_count, _ = compact(orders, lambda order: order[1] == "MOI")
    del orders[kept_count:]
    return before_count - kept_count


def merge_duplicates(orders: list) -> int:
    """Gộp các đơn trùng mã liền nhau tại chỗ, giữ đơn đầu mỗi nhóm, trả về số đơn đã gộp."""
    before_count = len(orders)
    write_idx = 0
    for read_idx in range(len(orders)):
        current = orders[read_idx]
        if write_idx == 0 or current[0] != orders[write_idx - 1][0]:
            orders[write_idx] = current
            write_idx += 1
    del orders[write_idx:]
    return before_count - write_idx


def reverse_in_place(orders: list) -> None:
    """Đảo ngược danh sách tại chỗ bằng hai chỉ số."""
    left_idx = 0
    right_idx = len(orders) - 1
    while left_idx < right_idx:
        orders[left_idx], orders[right_idx] = orders[right_idx], orders[left_idx]
        left_idx += 1
        right_idx -= 1


def cancel_order(orders: list, code: str) -> int:
    """Chuyển mọi đơn có mã code đang 'MOI' sang 'HUY', trả về số đơn được hủy."""
    normalized = normalize_order_code(code)
    cancelled_count = 0
    for order in orders:
        if order[0] == normalized and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    return cancelled_count