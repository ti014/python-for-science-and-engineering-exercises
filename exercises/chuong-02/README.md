# Chương 2 · Bài tập

## C02-E01 · Kiểm tra độ ẩm

Viết hàm `pump_command` trong `starter/irrigation_rules.py`.

- Ngoài miền `0..100`, trả về `"ERROR"`.
- Dưới 40%, trả về `"ON"`.
- Từ 40% trở lên, trả về `"OFF"`.

```powershell
python -m pytest exercises/chuong-02/tests -q
```
