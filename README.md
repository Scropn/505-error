# Exam Score Filter (`p2.py`)

Chương trình Python cho phép người dùng nhập danh sách điểm thi liên tục từ bàn phím, tự động lọc/kiểm tra tính hợp lệ của dữ liệu và trả về các thống kê cơ bản.

## 1. Tính năng chính
* **Nhập liệu linh hoạt:** Hỗ trợ nhập một hoặc nhiều điểm cùng lúc trên một dòng (cách nhau bởi dấu cách).
* **Kiểm tra dữ liệu hợp lệ (Validation):**
  * Chỉ chấp nhận các số thực trong thang điểm từ `0` đến `10`.
  * Nếu trên dòng nhập có bất kỳ điểm nào nằm ngoài khoảng `[0, 10]`, chương trình sẽ cảnh báo và bỏ qua toàn bộ dòng nhập đó để đảm bảo tính chính xác.
  * Bắt lỗi `ValueError` nếu người dùng nhập chữ hoặc ký tự không phải số (trừ từ khóa thoát).
* **Điều khiển thoát chương trình:** Nhập `exit` (không phân biệt chữ hoa/chữ thường) để dừng nhập và xem kết quả thống kê.
* **Thống kê tự động:** Trả về kết quả dưới dạng `dict` gồm:
  * Nếu không có điểm hợp lệ nào: `{"status": "empty", "count": 0}`.
  * Nếu có điểm hợp lệ: `status`, `count` (số lượng điểm), `highest` (điểm cao nhất), `lowest` (điểm thấp nhất), `average` (điểm trung bình làm tròn 2 chữ số thập phân).

## 2. Cách chạy chương trình
Đảm bảo máy đã cài đặt **Python 3.x**, mở terminal tại thư mục chứa file và chạy lệnh:

```bash
python p2.py
