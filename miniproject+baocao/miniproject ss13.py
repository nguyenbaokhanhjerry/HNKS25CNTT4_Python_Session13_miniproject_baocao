parking_lot = []   # Danh sách lưu trữ các xe trong bãi
auto_id = 1        # Tự động tăng ID cho mỗi xe

while True:
    choice = input("""
===============================================
        QUẢN LÝ BÃI XE - SMART PARKING
===============================================
    1. Check-in (Đăng ký xe vào)
    2. Bao cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình
===============================================
Nhập lựa chọn của bạn (1-5): """)

    match choice:
        case "1":
            # --- Check-in (Đăng ký xe vào) ---
            while True:
                plate = input("Nhập vào biển số xe: ").strip().upper()
                if plate == "":
                    print("Biển số không được để trống, hãy nhập lại!")
                    continue
                break

            # Kiểm tra trùng biển số
            found = False
            for car in parking_lot:
                if car["plate"] == plate:
                    print("Đã có biển số xe trong hệ thống")
                    found = True
                    break
            if found:
                continue

            # Nhập loại xe
            while True:
                type = input("Nhập vào loại xe (Xe máy / Ô tô): ").strip().capitalize()
                if type not in ["Xe máy", "Ô tô"]:
                    print("Loại xe không hợp lệ, hãy nhập lại!")
                    continue
                break

            # Nhập giờ vào
            while True:
                entry_time = input("Nhập giờ vào: ").strip()
                if not entry_time.isdigit():   # Kiểm tra phải là số
                    print("Giờ vào phải là số, hãy nhập lại!")
                    continue
                entry_time = int(entry_time)
                break

            # Thêm xe vào danh sách
            parking_lot.append({
                "id": auto_id,
                "plate": plate,
                "type": type,
                "entry_time": entry_time
            })
            auto_id += 1   # Tăng ID tự động
            print("Đã thêm xe vào bãi")

        case "2":
            # --- Báo cáo tồn kho (Hiển thị danh sách) ---
            print("Danh sách xe trong bãi:")
            if not parking_lot:
                print("Bãi xe rỗng")
                continue

            print(f"{'ID': <5} | {'Biển số xe': <10} | {'Loại xe': <7} | {'Giờ vào'}")
            for item in parking_lot:
                print(f"{item['id']:<5} | {item['plate']:<10} | {item['type']:<7} | {item['entry_time']}")

        case "3":
            # --- Tìm kiếm xe ---
            while True:
                search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
                if search_plate == "":
                    print("Dữ liệu không được để trống, hãy nhập lại!")
                    continue
                break

            found = False
            for car in parking_lot:
                if car["plate"] == search_plate:
                    print(f"Thông tin chi tiết: ID: {car['id']} | Biển số: {car['plate']} | Loại xe: {car['type']} | Giờ vào: {car['entry_time']}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy biển số {search_plate} trong hệ thống!")

        case "4":
            # --- Xử lý xe ra và tính phí ---
            while True:
                plate_checkout = input("Nhập biển số xe cần ra: ").strip().upper()
                if plate_checkout == "":
                    print("Dữ liệu không được để trống, hãy nhập lại!")
                    continue
                break

            found = False
            for car in parking_lot:
                if car["plate"] == plate_checkout:

                    # Nhập giờ ra
                    while True:
                        time_checkout = input("Nhập giờ ra: ").strip()
                        if not time_checkout.isdigit():
                            print("Giờ ra phải là số, hãy nhập lại!")
                            continue

                        time_checkout = int(time_checkout)

                        # Giờ ra phải >= giờ vào
                        if time_checkout < car["entry_time"]:
                            print("Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                            continue

                        break

                    # Tính phí gửi xe
                    total_time = (time_checkout - car["entry_time"]) * 5000
                    print(f"Tổng tiền phải trả: {total_time}")

                    # Xóa xe khỏi bãi
                    parking_lot.remove(car)
                    print(f"[Thành công]: Đã xóa xe ID {car['id']} thành công")
                    found = True
                    break

            if not found:
                print(f"Không tìm thấy biển số {plate_checkout} trong hệ thống!")
            
        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")
