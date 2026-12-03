def normalize(code: str) -> str:
    return code.strip().upper()


def find_transaction(codes: list[str], target: str, index: int = 0) -> int:
    clean_target = normalize(target)
    if not clean_target or not codes or index >= len(codes):
        return -1  # Trường hợp cơ sở: hết danh sách hoặc mã rỗng/không tìm thấy

    if normalize(codes[index]) == clean_target:
        return index

    return find_transaction(codes, target, index + 1)  # Ghép kết quả từ bước con tiếp theo


def count_matches(codes: list[str], target: str, index: int = 0) -> int:
    clean_target = normalize(target)
    if not clean_target or not codes or index >= len(codes):
        return 0  # Trường hợp cơ sở: không còn phần tử để đếm

    matched = 1 if normalize(codes[index]) == clean_target else 0
    return matched + count_matches(codes, target, index + 1)  # Phần ghép: cộng dồn kết quả đệ quy


def search_message(codes: list[str], target: str) -> str:
    clean_target = normalize(target)
    if not clean_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    first_idx = find_transaction(codes, clean_target, 0)
    if first_idx == -1:
        return f"Không tìm thấy giao dịch {clean_target}."

    total = count_matches(codes, clean_target, first_idx)
    line = first_idx + 1
    if total > 1:
        return f"Tìm thấy {clean_target} ở dòng {line} (mã xuất hiện {total} lần, cần kiểm tra trùng)."
    return f"Tìm thấy {clean_target} ở dòng {line}."