# PHÂN TÍCH LỖI – BÀI 5

## 1. Lỗi hàm total_seconds()

Tổng thời lượng hiện tại là 8:48.

Đổi sang giây: 8 × 60 + 48 = 528 giây.

So với tổng đúng 743 giây, chương trình thiếu:

743 - 528 = 215 giây.

215 giây chính là thời lượng bài ZM001. Nguyên nhân là vòng lặp bắt đầu từ `playlist.head.next`, bỏ qua node đầu tiên.

Sửa thành:

```python
current = playlist.head
```

Khi danh sách rỗng, `current` là `None`, vòng lặp không chạy và hàm trả về 0. Không còn báo lỗi.

## 2. Lỗi hàm longest_song()

Hai giá trị thời lượng được lấy từ `split()` đều thuộc kiểu chuỗi (`str`).

Python so sánh chuỗi theo thứ tự ký tự từ trái sang phải. Vì vậy, `"95" > "248"` cho kết quả `True` do ký tự `'9'` lớn hơn `'2'`.

Với danh sách `"ZM001 - 95"` và `"ZM002 - 1000"`, cách so sánh hiện tại chọn ZM001 - 95 vì `"1000" > "95"` là `False`.

Cần chuyển hai giá trị sang số nguyên:

```python
if int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1]):
```

Khi hai bài có thời lượng bằng nhau, chương trình giữ bài đứng trước vì sử dụng toán tử `>`, không thay đổi `best` khi hai giá trị bằng nhau.

Cần kiểm tra danh sách rỗng trước khi truy cập node:

```python
if playlist.head is None:
    return None
```

## 3. Lỗi hàm format_duration()

`format_duration(185)` trả về `3:5` vì `str(rest)` chuyển số 5 thành chuỗi `"5"`, không tự thêm số 0.

Có thể dùng `zfill(2)` để bổ sung số 0 phía trước:

```python
return str(minutes) + ":" + str(rest).zfill(2)
```

Kết quả là `3:05`.

## 4. Khả năng thay đổi danh sách và độ phức tạp

Ba hàm không làm thay đổi danh sách phát vì chỉ sử dụng biến `current` để duyệt, không thay đổi `head`, `next` hoặc giá trị của node.

- `total_seconds()`: O(n), vì duyệt qua toàn bộ n node.
- `longest_song()`: O(n), vì duyệt qua các node để tìm bài dài nhất.
- Bộ nhớ phụ của hai hàm trên: O(1).

## 5. Kết luận

Đã xác định và sửa các lỗi: bỏ sót node đầu tiên, so sánh thời lượng dưới dạng chuỗi, định dạng thiếu số 0 và chưa xử lý danh sách rỗng.
