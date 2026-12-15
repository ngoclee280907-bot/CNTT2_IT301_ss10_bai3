# PHÂN TÍCH VÀ THIẾT KẾ: MẪU IN SAPO

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| LinkedStack | Phần tử cần thêm hoặc lấy | Giá trị phần tử |
| check_template | Chuỗi mẫu in | None nếu hợp lệ, thông báo lỗi nếu sai |
| is_balanced | Chuỗi mẫu in | True hoặc False |
| add_template | Danh sách mẫu và mẫu mới | Thêm mẫu nếu hợp lệ |
| main | Lựa chọn từ bàn phím | Hiển thị menu và kết quả |

## 2. Luồng chương trình

- Người dùng chọn chức năng trong menu.
- Chọn 1 để xem danh sách mẫu in.
- Chọn 2 để thêm mẫu mới.
- Chọn 3 để kiểm tra mẫu in.
- Chọn 4 để thoát chương trình.

Khi kiểm tra, chương trình duyệt từng ký tự từ trái sang phải. Gặp ngoặc mở thì đưa vào Stack, gặp ngoặc đóng thì kiểm tra với ngoặc mở ở trên cùng. Các ký tự nằm trong dấu nháy kép sẽ được bỏ qua.

## 3. Bảng các trường hợp kiểm tra

| Trường hợp | Ví dụ | Kết quả |
|---|---|---|
| Ngoặc đúng | `{a}` | Hợp lệ |
| Ngoặc không khớp | `(a]` | Báo lỗi |
| Ngoặc đóng không có ngoặc mở | `a)` | Báo lỗi |
| Còn ngoặc chưa đóng | `{a` | Báo lỗi |
| Ngoặc bên trong dấu nháy | `"(a)"` | Hợp lệ |
| Dấu nháy chưa đóng | `"abc` | Báo lỗi |
| Sai thứ tự ngoặc | `([)]` | Báo lỗi |
| Nhiều loại ngoặc đúng | `([{}])` | Hợp lệ |

## 4. Trace chạy tay

### Trường hợp 1: Giảm (10%]

| Ký tự | Thao tác | Stack |
|---|---|---|
| ( | Thêm vào Stack | ( |
| 1 | Bỏ qua | ( |
| 0 | Bỏ qua | ( |
| % | Bỏ qua | ( |
| ] | Không khớp với ( | ( |

Kết quả: Không hợp lệ vì ngoặc đóng `]` không khớp với ngoặc mở `(`.

### Trường hợp 2: ([)]

| Ký tự | Thao tác | Stack |
|---|---|---|
| ( | Thêm vào Stack | ( |
| [ | Thêm vào Stack | ([ |
| ) | Không khớp với [ | ([ |

Kết quả: Không hợp lệ vì gặp `)` nhưng ngoặc mở gần nhất là `[`.

## 5. Vì sao chỉ đếm số ngoặc là chưa đủ?

Chỉ đếm số ngoặc mở và đóng không thể kiểm tra được thứ tự của chúng. Ví dụ `([)]` có 2 ngoặc mở và 2 ngoặc đóng nhưng vẫn sai. Vì vậy cần dùng Stack để kiểm tra ngoặc mở gần nhất có khớp với ngoặc đóng hay không.

## 6. Độ phức tạp

Gọi n là số ký tự của mẫu in:

- Thời gian kiểm tra: O(n), vì chương trình duyệt chuỗi một lần.
- Bộ nhớ: O(n) trong trường hợp có nhiều ngoặc mở.
- Các thao tác push, pop, peek: O(1).