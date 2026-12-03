from functools import lru_cache


def choose_count_v1(n: int, k: int) -> int:
    """
    Ý tưởng: Đệ quy có nhớ (memoization bằng lru_cache) dựa trên công thức Pascal
    C(n, k) = C(n-1, k-1) + C(n-1, k) cho hộp cuối cùng (chọn hoặc không chọn).
    Độ phức tạp: Thời gian O(n * k), không gian phụ (cache + call stack) O(n * k).
    """
    if k < 0 or k > n or n <= 0:
        return 0
    if k == 0 or k == n:
        return 1

    @lru_cache(maxsize=None)
    def _rec(cur_n: int, cur_k: int) -> int:
        if cur_k == 0 or cur_k == cur_n:
            return 1
        return _rec(cur_n - 1, cur_k - 1) + _rec(cur_n - 1, cur_k)

    return _rec(n, k)


def choose_count_v2(n: int, k: int) -> int:
    """
    Ý tưởng: Quy hoạch động tích lũy (công thức nhân hệ số nhị thức từng bước)
    C(n, k) = C(n, k-1) * (n - k + 1) // k, tính bằng số nguyên chính xác.
    Độ phức tạp: Thời gian O(k), không gian phụ O(1).
    """
    if k < 0 or k > n or n <= 0:
        return 0
    if k == 0 or k == n:
        return 1

    # Tận dụng tính đối xứng C(n, k) = C(n, n - k) để giảm số bước lặp
    if k > n - k:
        k = n - k

    result = 1
    for step in range(1, k + 1):
        result = result * (n - step + 1) // step

    return result


def prize_message(n: int, k: int) -> str:
    """Trả về thông báo cho giao diện trò chơi dựa trên choose_count_v2."""
    # Bẫy 3: Dữ liệu trò chơi không hợp lệ (n hoặc k <= 0)
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    # Bẫy 2 (trường hợp k > n): Không đủ ô
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    total_ways = choose_count_v2(n, k)
    return f"Có {total_ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 2))
    print(prize_message(40, 20))
    print(prize_message(60, 30))