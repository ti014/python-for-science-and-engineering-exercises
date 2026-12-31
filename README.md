# Python cho Khoa học và Kỹ thuật — Bài tập

Kho public dành cho sinh viên. Repo chứa file khởi đầu, test tự kiểm tra, notebook và dữ liệu mẫu đã được duyệt. Nội dung sách và lời giải giữ ở repo riêng.

## Bắt đầu nhanh

```powershell
git clone https://github.com/ti014/python-for-science-and-engineering-exercises.git
cd python-for-science-and-engineering-exercises
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
```

Trên macOS/Linux, dùng `source .venv/bin/activate`.

## Cấu trúc

- `exercises/chuong-NN/starter/` chứa file sinh viên cần sửa.
- `exercises/chuong-NN/tests/` chứa test tự kiểm tra.
- `notebooks/` chứa notebook hướng dẫn.
- `data/sample/` chứa dữ liệu nhỏ được phép chia sẻ.

Test của bài có thể thất bại khi starter còn TODO. Đó là tín hiệu để hoàn thành bài, không phải lỗi cài đặt.

## Phạm vi bản đầu

Bản đầu gồm Chương 1 đến Chương 5 và notebook Chương 1, Chương 2. Các chương dùng dữ liệu hoặc hình chưa chốt quyền sẽ thêm sau khi kiểm tra riêng.

## Liên kết

Đọc sách và mở Python Studio từ liên kết trong giáo trình. Hai nơi dùng cùng mã bài `C01-E01` đến `C05-E01`.

## Giấy phép

Code bài tập dùng MIT. Dữ liệu hoặc hình bên thứ ba, nếu được thêm sau này, sẽ giữ giấy phép và ghi công riêng trong thư mục chứa tệp.
