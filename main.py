"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            print("CÁC MẪU IN:")
            for i, template in enumerate(templates, start=1):
                print(f"{i}. {template}")
        elif choice == "2":
            try:
                text = clean(input("Nhập mẫu in: "))
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print("1. Chỉ kiểm tra hợp lệ")
            print("2. Kiểm tra chi tiết")
            mode = input("Chọn cách kiểm tra: ").strip()
            if mode not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            try:
                text = clean(input("Nhập mẫu cần kiểm tra: "))
                error = check_template(text)
                if error is None:
                    print("Hợp lệ")
                elif mode == "1":
                    print("Không hợp lệ")
                else:
                    print("Không hợp lệ")
                    print(error)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            if choice.isdigit():
                print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    main()
