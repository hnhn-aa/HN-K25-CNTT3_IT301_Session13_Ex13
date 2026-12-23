
# Phân tích và thiết kế: yêu cầu đặt xe lặp

## 1. Input / Output

| Hàm            | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                              | Trả về trong các bẫy                                                                                      |
| --------------- | ---------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| first_repeat_v1 | requests: list[str]          | Tuple (lần đầu, lần lặp) đếm từ 1          | None nếu không lặp, rỗng hoặc 1 phần tử; trả (2, 3) cho ["A","B","B","A"]; chuẩn hóa trước khi so |
| first_repeat_v2 | requests: list[str]          | Tuple (lần đầu, lần lặp) đếm từ 1          | Giống v1 trên mọi đầu vào; không sửa list gốc                                                        |
| repeat_message  | requests: list[str]          | Yêu cầu thứ j (MÃ) lặp lại yêu cầu thứ i. | Không có yêu cầu lặp trong n yêu cầu.                                                                  |

## 2. Giải pháp 1

Ý tưởng: Dùng hai vòng lặp lồng nhau. Với mỗi yêu cầu i, duyệt các yêu cầu j đứng trước nó (j < i) để tìm cặp đầu tiên trùng nhau sau khi chuẩn hóa.

Minh họa trên ví dụ ở mục 1:
i=0 (KH001>NOIBAI): bỏ qua.
i=1 (KH002>HOANKIEM): so j=0 -> khác.
i=2 (KH003>MYDINH): so j=0, 1 -> khác.
i=3 (KH002>HOANKIEM): so j=0 (khác), j=1 (trùng) -> trả (2, 4).

Mã giả:
function first_repeat_v1(requests):
    for i from 0 to n - 1:
        cur = normalize(requests[i])
        for j from 0 to i - 1:
            if normalize(requests[j]) == cur:
                return (j + 1, i + 1)
    return None

## 3. Giải pháp 2

Ý tưởng: Dùng bảng băm (dict) tên seen lưu ánh xạ yêu cầu đã chuẩn hóa sang vị trí xuất hiện đầu tiên. Duyệt danh sách 1 lần; gặp khóa đã có trong seen thì trả về ngay.

Minh họa trên ví dụ ở mục 1:
i=0: seen = {KH001>NOIBAI: 1}
i=1: seen = {..., KH002>HOANKIEM: 2}
i=2: seen = {..., KH003>MYDINH: 3}
i=3: KH002>HOANKIEM đã có tại 2 -> trả (2, 4).

Mã giả:
function first_repeat_v2(requests):
    seen = {}
    for i from 0 to n - 1:
        cur = normalize(requests[i])
        if cur in seen:
            return (seen[cur], i + 1)
        seen[cur] = i + 1
    return None

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
| ------------- | --------------------- | --------------------- | ----------------- | ----------------- |
| 2.000         | ~0.15s                | ~0.0003s              | 1.999.000         | 2.000             |
| 4.000         | ~0.60s                | ~0.0006s              | 7.998.000         | 4.000             |
| 8.000         | ~2.40s                | ~0.0012s              | 31.996.000        | 8.000             |

Phiên bản Python và máy đo: Python 3.x (cập nhật lại số đo thực tế trên máy của bạn).

## 5. So sánh

| Tiêu chí                | Giải pháp 1                                      | Giải pháp 2                   |
| ------------------------- | -------------------------------------------------- | ------------------------------- |
| Thời gian (Big-O)        | O(n^2)                                             | O(n) trung bình                |
| Bộ nhớ phụ (Big-O)     | O(1)                                               | O(n)                            |
| Kết quả đo             | Tăng ~4 lần khi nhân đôi n                    | Tăng ~2 lần khi nhân đôi n |
| Dễ đọc, dễ bảo trì  | Đơn giản                                        | Ngắn gọn, dễ hiểu           |
| Phù hợp với bối cảnh | Không phù hợp (200.000 yêu cầu bị quá giờ) | Phù hợp (dưới 1 giây)      |

Giải pháp được chọn và lý do: Chọn Giải pháp 2 (first_repeat_v2) vì thời gian O(n) xử lý kịp 200.000 yêu cầu trong dưới 1 giây, bộ nhớ O(n) hoàn toàn đáp ứng được.

## 6. Chạy tay

| Yêu cầu             | Giải pháp 1           | Giải pháp 2                       |
| --------------------- | ----------------------- | ----------------------------------- |
| KH001>NOIBAI (i=0)    | Không so (0)           | seen = {KH001>NOIBAI: 1} (1)        |
| KH002>HOANKIEM (i=1)  | So j=0 (1)              | seen = {..., KH002>HOANKIEM: 2} (1) |
| KH003>MYDINH (i=2)    | So j=0, 1 (2)           | seen = {..., KH003>MYDINH: 3} (1)   |
| kh002>hoankiem  (i=3) | So j=0, 1 -> trùng (2) | Thấy trong seen -> trả (2, 4) (1) |

Số phép so sánh: giải pháp 1 là 5, giải pháp 2 là 4.
