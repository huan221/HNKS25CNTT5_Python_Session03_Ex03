print("=== HỆ THỐNG NHẬP LIỆU NHÂN SỰ ===")

# Lặp 3 lần
for i in range(1, 4):
    print("\nNhân viên số", i)

    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id.strip() == "" or full_name.strip() == "":
        print("LỖI: Mã nhân viên hoặc họ tên không hợp lệ!")
    else:
        print("\n--- HỒ SƠ NHÂN SỰ ---")
        print("Mã nhân viên:", employee_id)
        print("Họ tên:", full_name)
        print("Phòng ban:", department)
        print("---------------------")

print("\nĐã hoàn thành nhập 3 nhân viên!")