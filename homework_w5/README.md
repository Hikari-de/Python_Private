# Buổi 05 · Thư viện mini

Mỗi bài nằm trong một thư mục riêng, có file `library.py` chạy độc lập:
```

## Bài 1 · `bai1/`
- Class `Book(title, author)`; `__init__` lưu `title`, `author` và `_borrowed = False` (sách mới chưa mượn).
- `describe()` **trả về** chuỗi `"Tên sách — Tác giả"` bằng f-string (không `print` bên trong).

## Bài 2 · `bai2/`
- Thêm property chỉ đọc `is_borrowed` (chỉ có getter, không có setter) đọc từ thuộc tính nội bộ `_borrowed`; gọi `a.is_borrowed`, không có ngoặc.
- `borrow()` / `return_book()`: kiểm tra trạng thái hiện tại; nếu hợp lệ thì đổi trạng thái và trả `True`, ngược lại giữ nguyên và trả `False`.

## Bài 3 · `bai3/`
- Tạo hai sách `a`, `b` rồi gọi theo đúng bảng đề; `b` không bị ảnh hưởng vì trạng thái là thuộc tính của từng đối tượng (`self._borrowed`).
- Thử thêm: `self._history = []` tạo trong `__init__` (mỗi sách một list riêng, tránh list dùng chung ở cấp class); chỉ `append("borrow")`/`append("return")` khi thao tác thành công. Property `history` trả bản sao để bên ngoài không sửa trực tiếp.
- Kết quả: `a.history == ["borrow", "return"]`, `b.history == []`.
