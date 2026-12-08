"""Các hàm nghiệp vụ và đo hiệu năng cho sao kê MB Bank."""
import sys
import timeit


def make_txs() -> list[list]:
    """Tạo lịch sử giao dịch mẫu theo thứ tự cũ trước, mới sau."""
    return [
        ["MB001", "Lương tháng 10", 15000000],
        ["MB002", "Mua laptop", -22000000],
        ["MB003", "Chuyển khoản cho mẹ", -2000000],
        ["MB004", "Hoàn tiền Shopee", 120000],
        ["MB005", "Tiền nhà", -4500000],
    ]


def make_big_txs(n: int) -> list[list]:
    """Tạo n giao dịch giả lập có mã MB000001... theo thứ tự thời gian."""
    return [[f"MB{index:06d}", f"Giao dịch {index}", 1000 if index % 2 else -1000]
            for index in range(1, n + 1)]


def money(amount: int) -> str:
    """Định dạng số tiền có dấu, dấu chấm phân tách hàng nghìn và hậu tố đồng."""
    sign = "+" if amount > 0 else "-"
    return f"{sign}{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs: list) -> list:
    """Tạo sao kê mới nhất trước bằng cách chèn từng giao dịch vào đầu."""
    statement = []
    for tx in txs:
        statement.insert(0, tx)
    return statement


def latest_first(txs: list, k: int) -> list:
    """Trả về tối đa k giao dịch mới nhất trước mà không sửa lịch sử."""
    result = []
    if k <= 0:
        return result
    start_idx = len(txs) - 1
    stop_idx = max(-1, len(txs) - k - 1)
    for index in range(start_idx, stop_idx, -1):
        result.append(txs[index])
    return result


def add_tx(txs: list, content: str, amount_text: str) -> list:
    """Kiểm tra và thêm giao dịch mới; mã tăng theo số giao dịch hiện có."""
    normalized_content = content.strip()
    if not normalized_content:
        raise ValueError("Nội dung không được để trống")
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)") from None
    if amount == 0:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
    new_tx = [f"MB{len(txs) + 1:03d}", normalized_content, amount]
    txs.append(new_tx)
    return new_tx


def capacity_steps(n: int) -> list[tuple[int, int]]:
    """Trả về (số phần tử, getsizeof) lúc tạo list và mỗi lần dung lượng đổi."""
    if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= 100:
        raise ValueError("Số phần tử phải là số nguyên từ 1 đến 100")
    data = []
    steps = [(0, sys.getsizeof(data))]
    previous_size = sys.getsizeof(data)
    for _ in range(n):
        data.append(None)
        current_size = sys.getsizeof(data)
        if current_size != previous_size:
            steps.append((len(data), current_size))
            previous_size = current_size
    return steps


def benchmark(sizes=(20000, 40000, 80000), number=1) -> list[tuple[int, float, float]]:
    """Đo thời gian trung bình (ms) của hai cách tạo sao kê cho từng kích thước."""
    rows = []
    for size in sizes:
        txs = make_big_txs(size)
        slow_ms = timeit.timeit(lambda: statement_slow(txs), number=number) * 1000 / number
        fast_ms = timeit.timeit(lambda: latest_first(txs, size), number=number) * 1000 / number
        rows.append((size, slow_ms, fast_ms))
    return rows
