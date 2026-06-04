# Phân tích Input/Output (Đầu vào/Đầu ra)
# * Dữ liệu đầu vào (Input):
#   - Lựa chọn Menu: Chuỗi ký tự số từ "1" đến "5".
#   - Thông tin Check-in:
#     + plate (Biển số): Chuỗi ký tự. Không được để trống.
#     + type (Loại xe): Chuỗi số nguyên, "1" (Xe máy) hoặc "2" (Ô tô).
#     + entry_time (Giờ vào): Chuỗi số nguyên, [0..24].
#   - Thông tin Check-out / Tìm kiếm:
#     + Biển số cần tìm/cần ra: Chuỗi ký tự.
#     + exit_time (Giờ ra): Chuỗi số nguyên, điều kiện exit_time >= entry_time.
# * Dữ liệu đầu ra mong đợi (Output):
#   - Giao diện: Menu điều hướng duy trì liên tục.
#   - Báo cáo tồn kho: Danh sách phương tiện hiển thị dạng bảng có căn lề.
#   - Chi tiết phương tiện: Chuỗi hiển thị đối tượng Dictionary.
#   - Tính phí: Số nguyên (VNĐ) theo công thức: (Giờ ra - Giờ vào) * Đơn giá.
#   - Hệ thống thông báo: [Thành công] hoặc [Lỗi] theo bảng mã ERR-01 đến ERR-05.

# Đề xuất giải pháp thiết kế
# * Cấu trúc lưu trữ: Sử dụng một List (parking_lot) chứa các Dictionary đại diện 
#   cho phương tiện với 4 key: id, plate, type, entry_time.
# * Kiểm soát luồng (Robustness): Dùng vòng lặp while True bao bọc menu. 
#   Để chống crash hệ thống khi người dùng cố tình nhập chữ vào trường bắt buộc 
#   nhập số, nhận toàn bộ input ở dạng chuỗi, sau đó dùng phương thức .isdigit() 
#   kiểm tra trước khi ép kiểu sang int().
# * Nghiệp vụ CRUD:
#   - C (Create/Check-in): Kiểm tra trùng lặp biển số, tạo dict và .append() vào List.
#   - R (Read/Báo cáo): Duyệt vòng lặp và dùng f-string căn lề in dạng bảng.
#   - D (Delete/Check-out): Tìm xe, tính phí, sau đó .remove() khỏi List.

# Thiết kế thuật toán (Pseudocode)
# KHỞI TẠO danh sách rỗng parking_lot = []
# KHỞI TẠO current_id = 1
# KHỞI TẠO PRICE_MOTO = 5000, PRICE_CAR = 10000

# BẮT ĐẦU VÒNG LẶP VÔ HẠN (while True):
#     IN Menu (Từ 1 đến 5)
#     NHẬP choice_str 
#     NẾU choice_str không phải số HOẶC không nằm trong [1..5]:
#         IN Lỗi ERR-05 VÀ TIẾP TỤC  
#     LỰA CHỌN = int(choice_str)
#     NẾU LỰA CHỌN == 1 (Check-in):
#         NHẬP plate. NẾU trống -> Báo lỗi
#         NẾU plate trùng lặp -> Báo lỗi ERR-01
#         NHẬP type (Chỉ nhận 1 hoặc 2) -> NẾU sai báo lỗi ERR-02
#         NHẬP entry_time (Chỉ nhận 0..24)
#         TẠO dictionary xe và THÊM vào parking_lot
#         IN Thông báo Thành công
#     NẾU LỰA CHỌN == 2 (Báo cáo):
#         NẾU parking_lot rỗng -> Thông báo bãi trống
#         NGƯỢC LẠI -> IN tiêu đề và DUYỆT parking_lot để in dữ liệu căn lề
#     NẾU LỰA CHỌN == 3 (Tìm kiếm):
#         NHẬP plate_search
#         TÌM xe -> NẾU có IN chi tiết, NẾU KHÔNG IN lỗi ERR-04
#     NẾU LỰA CHỌN == 4 (Check-out):
#         NHẬP plate_out
#         TÌM xe -> NẾU KHÔNG có IN lỗi ERR-04
#         NHẬP exit_time -> NẾU exit_time < entry_time IN lỗi ERR-03
#         TÍNH total_fee = (exit_time - entry_time) * Đơn giá
#         IN total_fee
#         XÓA xe khỏi parking_lot
#         IN Thông báo Thành công
#     NẾU LỰA CHỌN == 5 (Thoát):
#         IN Lời chào VÀ DỪNG chương trình (break)



parking_lot = []
current_id = 1

PRICE_MOTO = 5000
PRICE_CAR = 10000

while True:
    print("\n==========================================")
    print("      QUẢN LÝ BÃI XE - SMART PARKING      ")
    print("==========================================")
    print("  1. Check-in (Đăng ký xe vào)")
    print("  2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("  3. Tìm kiếm xe (Theo biển số)")
    print("  4. Check-out (Xử lý xe ra & Tính phí)")
    print("  5. Thoát chương trình")
    print("==========================================")
    
    choice_str = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if not choice_str.isdigit() or int(choice_str) not in [1, 2, 3, 4, 5]:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue
        
    choice = int(choice_str)

    if choice == 1:
        print("\n[*] Đang xử lý: Check-in...")
        plate = input("Nhập biển số xe: ").strip()
        
        if not plate:
            print("[Lỗi]: Biển số không được để trống!")
            continue

        is_duplicate = False
        for vehicle in parking_lot:
            if vehicle['plate'] == plate:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            continue

        while True:
            v_type_str = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if v_type_str.isdigit() and int(v_type_str) in [1, 2]:
                v_type = int(v_type_str)
                break
            print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

        while True:
            entry_time_str = input("Nhập giờ vào (0-24): ").strip()
            if entry_time_str.isdigit() and 0 <= int(entry_time_str) <= 24:
                entry_time = int(entry_time_str)
                break
            print("[Lỗi]: Giờ vào phải từ 0 đến 24 (chỉ nhập số)!")

        vehicle = {
            'id': current_id,
            'plate': plate,
            'type': v_type,
            'entry_time': entry_time
        }
        parking_lot.append(vehicle)
        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")
        current_id += 1

    elif choice == 2:
        print("\n[*] Đang xử lý: Báo cáo tồn kho...")
        
        if len(parking_lot) == 0:
            print("[Thông báo: Bãi xe hiện đang trống!]")
        else:
            print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào':<10}")
            print("-" * 50)
            for v in parking_lot:
                type_str = "Xe máy" if v['type'] == 1 else "Ô tô"
                print(f"{v['id']:<5} | {v['plate']:<15} | {type_str:<10} | {v['entry_time']:<10}")

    elif choice == 3:
        print("\n[*] Đang xử lý: Tìm kiếm...")
        plate_search = input("Nhập biển số xe cần tìm: ").strip()
        
        found_vehicle = None
        for v in parking_lot:
            if v['plate'] == plate_search:
                found_vehicle = v
                break
        
        if found_vehicle:
            print(f"Thông tin chi tiết: {found_vehicle}")
        else:
            print(f"[Lỗi]: Không tìm thấy biển số {plate_search} trong hệ thống!")

    elif choice == 4:
        print("\n[*] Đang xử lý: Check-out...")
        plate_out = input("Nhập biển số xe cần ra: ").strip()
        
        found_vehicle = None
        for v in parking_lot:
            if v['plate'] == plate_out:
                found_vehicle = v
                break
        
        if not found_vehicle:
            print(f"[Lỗi]: Không tìm thấy biển số {plate_out} trong hệ thống!")
            continue

        while True:
            exit_time_str = input("Nhập giờ ra: ").strip()
            if exit_time_str.isdigit():
                exit_time = int(exit_time_str)
                if exit_time >= found_vehicle['entry_time']:
                    break
                else:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
            else:
                print("[Lỗi]: Vui lòng nhập giờ bằng chữ số!")

        hours_parked = exit_time - found_vehicle['entry_time']
        rate = PRICE_MOTO if found_vehicle['type'] == 1 else PRICE_CAR
        total_fee = hours_parked * rate
        
        print(f"Tổng phí phải trả: {total_fee} VNĐ")
        
        parking_lot.remove(found_vehicle)
        print(f"[Thành công]: Đã xóa xe ID {found_vehicle['id']} thành công!")

    elif choice == 5:
        print("Hệ thống đang tắt. Tạm biệt!")
        break