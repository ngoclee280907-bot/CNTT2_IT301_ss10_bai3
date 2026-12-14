# PHÂN TÍCH VÀ THIẾT KẾ: MẪU IN SAPO

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| LinkedStack | Phần tử cần thêm hoặc lấy | Giá trị phần tử và kích thước ngăn xếp |
| check_template | Chuỗi mẫu in | None nếu hợp lệ, thông báo lỗi nếu sai |
| is_balanced | Chuỗi mẫu in | True hoặc False |
| add_template | Danh sách mẫu và mẫu mới | Thêm mẫu nếu hợp lệ |
| main | Lựa chọn từ bàn phím | Hiển thị menu và kết quả |

## 2. Luồng chương trình

- Người dùng chọn chức năng trong menu
- Chức năng 1: Hiển thị danh sách mẫu in
- Chức năng 2: Nhập mẫu mới, kiểm tra rồi thêm vào danh sách nếu hợp lệ
- Chức năng 3: Kiểm tra mẫu in theo hai chế độ: chỉ xem kết quả hoặc xem chi tiết lỗi
- Chức năng 4: Thoát chương trình

Khi kiểm tra, chương trình duyệt từng ký tự từ trái sang phải. Nếu gặp ngoặc mở thì đưa vào ngăn xếp. Nếu gặp ngoặc đóng thì so sánh với ngoặc mở ở đỉnh ngăn xếp
Các ký tự nằm trong dấu nháy kép được bỏ qua khi kiểm tra ngoặc

## 3. Chạy tay check_template

| Mẫu | Diễn biến ngăn xếp | Kết luận |
|---|---|---|
| `{a}` | Thêm `{`, gặp `}` thì lấy ra | Hợp lệ |
| `(a]` | Có `(` nhưng gặp `]` không khớp | Báo lỗi vị trí 3 |
| `{a` | Còn `{` chưa được đóng | Báo lỗi vị trí 1 |
| `"({a})"` | Bỏ qua các dấu ngoặc trong dấu nháy kép | Hợp lệ |

## 4. Big-O, bộ nhớ

Gọi n là số ký tự của mẫu in
- Thời gian kiểm tra: O(n), vì chương trình duyệt chuỗi một lần
- Bộ nhớ: O(n) trong trường hợp có nhiều ngoặc mở chưa được đóng
- Các thao tác push, pop, peek của LinkedStack có độ phức tạp O(1)