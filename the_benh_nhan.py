import random

# 1. Nhập thông tin bệnh nhân
ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = int(input("Nhập năm sinh: "))        # ép kiểu int
so_dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi = float(input("Nhập chi phí khám: "))   # ép kiểu float

# 2. Tạo mã bệnh nhân: BN + Năm sinh + 3 số ngẫu nhiên
ma_bn = "BN" + str(nam_sinh) + str(random.randint(100, 999))

# 3. Hiển thị thẻ bệnh nhân kèm kiểu dữ liệu (dùng type())
print("\n--- THẺ BỆNH NHÂN ---")
print("Mã BN      :", ma_bn)
print()
print("Tên        :", ten, f"({type(ten).__name__})")
print("Giới tính  :", gioi_tinh, f"({type(gioi_tinh).__name__})")
print("Năm sinh   :", nam_sinh, f"({type(nam_sinh).__name__})")
print("Điện thoại :", so_dien_thoai, f"({type(so_dien_thoai).__name__})")
print("Email      :", email, f"({type(email).__name__})")
print("Triệu chứng:", trieu_chung, f"({type(trieu_chung).__name__})")
print("Chi phí    :", chi_phi, "VND", f"({type(chi_phi).__name__})")
