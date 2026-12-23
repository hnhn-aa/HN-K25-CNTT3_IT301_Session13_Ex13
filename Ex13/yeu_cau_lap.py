"""Phát hiện yêu cầu đặt xe bị gửi lặp trên ứng dụng Xanh SM."""


def normalize(request):
    """Có sẵn. Yêu cầu chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return request.strip().upper()


def first_repeat_v1(requests):
    """Giải pháp 1: cặp (vị trí lần đầu, vị trí lặp) của yêu cầu lặp sớm nhất (vị trí đếm từ 1), không có thì None."""
    n = len(requests)
    for i in range(n):
        current = normalize(requests[i])
        for j in range(i):
            if normalize(requests[j]) == current:
                return (j + 1, i + 1)
    return None


def first_repeat_v2(requests):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    seen = {}
    for i, request in enumerate(requests):
        current = normalize(request)
        if current in seen:
            return (seen[current], i + 1)
        seen[current] = i + 1
    return None


def repeat_message(requests):
    """Dòng thông báo cho nhóm hỗ trợ."""
    result = first_repeat_v2(requests)
    if result is None:
        return f"Không có yêu cầu lặp trong {len(requests)} yêu cầu."
    first_pos, repeat_pos = result
    normalized_request = normalize(requests[repeat_pos - 1])
    return f"Yêu cầu thứ {repeat_pos} ({normalized_request}) lặp lại yêu cầu thứ {first_pos}."


if __name__ == "__main__":
    requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]
    print(first_repeat_v1(requests), first_repeat_v2(requests))
    print(repeat_message(requests))
    print(repeat_message(["KH001>NOIBAI", "KH001>MYDINH", "KH002>NOIBAI"]))
    print(repeat_message([]))
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    print(repeat_message(big))