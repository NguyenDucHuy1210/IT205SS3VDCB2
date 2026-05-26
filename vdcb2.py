print("=== HỆ THỐNG XỬ LÝ VÀ TÍNH THƯỞNG TẾT ===")

try:
    num_employees = int(input("Nhập số lượng nhân viên cần tính thưởng: "))
except ValueError:
    print("Lỗi: Số lượng nhân viên phải là số nguyên!")
    exit()

for i in range(1, num_employees + 1):
    print(f"\n--- Xử lý nhân viên thứ {i} ---")

    while True:
        try:
            working_days = int(input(f"Nhập số ngày công của nhân viên {i}: "))

            if working_days >= 0:
                break

            print("Lỗi: Số ngày công không được là số âm! Vui lòng nhập lại.")

        except ValueError:
            print("Lỗi: Định dạng nhập vào phải là số nguyên!")

    if working_days == 0:
        print(f"[CẢNH BÁO HR]: Nhân viên {i} nghỉ không lương cả tháng (0 ngày công).")
        print("-> Hệ thống: Không tính thưởng, Không gửi email chúc mừng.")
        continue

    BONUS_PER_DAY = 200000
    total_bonus = working_days * BONUS_PER_DAY

    print(f"-> Kết quả: Nhân viên {i} đạt {working_days} ngày công.")
    print(f"-> Thưởng Tết: {total_bonus:,.0f} VNĐ")
    print(f"-> [Hệ thống]: Đã tự động gửi email chúc mừng nhận thưởng tới nhân viên {i}.")

print("\n" + "=" * 45)
print("  HOÀN THÀNH QUY TRÌNH XỬ LÝ THƯỞNG TẾT")
print("=" * 45)