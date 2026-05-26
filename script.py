for i in range(3):
    print(f"\n==== TIẾP NHẬN NHÂN SỰ THỨ {i + 1} ====")
    
    emp_id = input("Nhập mã nhân viên: ").strip()
    full_name = input("Nhập họ và tên nhân viên: ").strip()
    department = input("Nhập phòng ban công tác: ").strip()
    
    if not emp_id or not full_name:
        print("Mã nhân viên hoặc Họ tên không được bỏ trống!")
        continue
        
    print("\n" + "*" * 15 + " PHIẾU HỒ SƠ ĐIỆN TỬ " + "*" * 15)
    print(f" MÃ NHÂN VIÊN : {emp_id.upper()}")
    print(f" HỌ VÀ TÊN    : {full_name.upper()}")
    print(f" PHÒNG BAN    : {department if department else 'Chưa xếp phòng'}")
    print("*" * 51)

print("\n Thao tác hoàn thành. Hệ thống khởi tạo hồ sơ kết thúc!")