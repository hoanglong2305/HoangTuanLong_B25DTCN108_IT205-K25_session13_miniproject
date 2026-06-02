parking_lot = []
next_id = 1

while True:
    print("\n--- MENU QUẢN LÝ BÃI XE ---")
    print("1. Check-in")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out")
    print("5. Thoát")
    
    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case '1':
            plate = input("Nhập biển số: ")

            is_duplicate = False
            for car in parking_lot:
                if car['plate'] == plate:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("ERR-03: Biển số đã tồn tại!")
            else:
                v_type = input("Loại xe (1: Xe máy, 2: Ô tô): ")
                entry = int(input("Giờ vào: "))

                new_car = {"id": next_id, "plate": plate, "type": v_type, "entry_time": entry}
                parking_lot.append(new_car)
                next_id += 1
                print("Check-in thành công!")

        case '2':
            if not parking_lot:
                print("Bãi xe trống!")
            else:
                print(f"{'ID':<5} {'Biển số':<15} {'Loại':<10} {'Giờ vào'}")
                for car in parking_lot:
                    match car['type']:
                        case '1': t = "Xe máy"
                        case '2': t = "Ô tô"
                        case _: t = "Không xác định"
                        
                    print(f"{car['id']:<5} {car['plate']:<15} {t:<10} {car['entry_time']}")

        case '3':
            search_plate = input("Nhập biển số cần tìm: ")
            found = False
            for car in parking_lot:
                if car['plate'] == search_plate:
                    print(f"Thông tin: {car}")
                    found = True
                    break
            if not found:
                print("ERR-04: Không tìm thấy xe!")

        case '4':
            out_plate = input("Nhập biển số xe ra: ")
            for car in parking_lot:
                if car['plate'] == out_plate:
                    out_time = int(input("Nhập giờ ra: "))
                    if out_time < car['entry_time']:
                        print("Lỗi: Giờ ra < Giờ vào!")
                    else:
                        match car['type']:
                            case '1': price = 5000
                            case '2': price = 20000
                            case _: price = 0
                            
                        total = (out_time - car['entry_time']) * price
                        print(f"Phí thanh toán: {total} VNĐ")
                        parking_lot.remove(car)
                        print("Check-out thành công!")
                    break
            else:
                print("Không tìm thấy biển số này!")

        case '5':
            print("Tạm biệt!")
            break
        
        case _:
            print("Lỗi: Lựa chọn không hợp lệ!")