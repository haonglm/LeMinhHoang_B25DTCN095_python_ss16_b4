patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

# Hàm phụ trợ 1: Tìm vị trí index của bệnh nhân trong list dựa theo Mã BN
def find_patient_index(records, patient_id):
    id_clean = patient_id.strip().upper()
    for index, record in enumerate(records):
        # Kiểm tra chuỗi có bắt đầu bằng Mã BN
        if record.startswith(id_clean + "-"):
            return index
    return -1

# Hàm phụ trợ 2: Kiểm tra tính hợp lệ của năm sinh
def validate_birth_year(year_input):
    if not year_input.isdigit():
        return False
        
    year_int = int(year_input)
    # Kiểm tra giá trị từ 1900 đến năm hiện tại là 2026
    if year_int < 1900 or year_int > 2026:
        return False
    return True

# Hàm phụ trợ 3: Chuẩn hóa chuỗi, biến dấu gạch ngang '-' thành khoảng trắng ' '
def clean_hyphen(text_input):
    if "-" in text_input:
        return text_input.replace("-", " ")
    return text_input

# Chức năng 1: Xem danh sách hồ sơ bệnh án
def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for index, record in enumerate(records, start=1):
        # Bóc tách chuỗi bằng dấu gạch ngang
        list_split = record.split("-")
        
        bag_id = list_split[0]
        name = list_split[1]
        birth_year = list_split[2]
        diagnosis = list_split[3]
        
        print(f"{index}. [{bag_id}] {name:<16} | Năm sinh: {birth_year} | Chẩn đoán: {diagnosis}")
    print("-" * 74)

# Chức năng 2: Thêm hồ sơ bệnh nhân mới
def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    # Vòng lặp nhập và validate Mã BN
    while True:
        new_id = input("Nhập mã bệnh nhân: ").strip().upper()
        if new_id == "":
            print("Mã bệnh nhân không được để trống!")
            continue
            
        if find_patient_index(records, new_id) != -1:
            print("Mã bệnh nhân đã tồn tại!")
            continue
        else:
            break

    # Vòng lặp nhập và validate Tên BN
    while True:
        name_raw = input("Nhập tên bệnh nhân: ").strip()
        if name_raw == "":
            print("Tên bệnh nhân không được để trống!")
            continue
        name_clean = clean_hyphen(name_raw)
        name = name_clean.title()
        break

    # Vòng lặp nhập và validate Năm sinh
    while True:
        year_str = input("Nhập năm sinh: ").strip()
        if validate_birth_year(year_str) == False:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        else:
            break

    # Vòng lặp nhập và validate Chẩn đoán
    while True:
        diag_raw = input("Nhập chẩn đoán: ").strip()
        if diag_raw == "":
            print("Chẩn đoán không được để trống!")
            continue
        diag_clean = clean_hyphen(diag_raw)
        diagnosis = diag_clean.capitalize()
        break

    # Gộp 4 thông tin thành 1 chuỗi bằng phương thức .join()
    new_record_data = [new_id, name, year_str, diagnosis]
    new_record_string = "-".join(new_record_data)
    
    # Thêm trực tiếp chuỗi mới vào mảng hồ sơ gốc
    records.append(new_record_string)
    print("Thêm hồ sơ bệnh nhân thành công!")

# Chức năng 3: Cập nhật chẩn đoán theo Mã BN
def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    search_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    if search_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    # Tìm vị trí index của bệnh nhân trong list
    flag_index = find_patient_index(records, search_id)
    
    if flag_index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {search_id}!")
    else:
        target_record = records[flag_index]
        list_split = target_record.split("-")
        
        print(f"Tìm thấy bệnh nhân: {list_split[1]}")
        print(f"Chẩn đoán hiện tại: {list_split[3]}")
        
        while True:
            new_diag_raw = input("Nhập chẩn đoán mới: ").strip()
            if new_diag_raw == "":
                print("Chẩn đoán bệnh không được để trống!")
                continue
            
            new_diag_clean = clean_hyphen(new_diag_raw)
            new_diagnosis = new_diag_clean.capitalize()
            break
            
        # Áp dụng tính bất biến của String: Tách mảng rồi sửa phần tử cuối sau đó ghép lại chuỗi mới
        record_elements = target_record.split("-")
        record_elements[3] = new_diagnosis  # Thay đổi chẩn đoán ở vị trí index 3
        
        new_record_string = "-".join(record_elements)
        
        # Ghi đè lại vào mảng gốc
        records[flag_index] = new_record_string
        print("Cập nhật chẩn đoán thành công!")

# Chức năng 4: Báo cáo phân loại theo độ tuổi
def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    child_count = 0
    adult_count = 0
    elderly_count = 0
    
    current_year = 2026 # Lấy mốc thời gian hiện tại của hệ thống năm 2026
    
    for record in records:
        list_split = record.split("-")
        birth_year = int(list_split[2])
        
        # Công thức tính tuổi
        age = current_year - birth_year
        
        if age < 16:
            child_count += 1
        elif age <= 60:
            adult_count += 1
        else:
            elderly_count += 1
            
    print(f"Trẻ em: {child_count} bệnh nhân")
    print(f"Trưởng thành: {adult_count} bệnh nhân")
    print(f"Người cao tuổi: {elderly_count} bệnh nhân")
    print("-" * 38)

if __name__ == '__main__':
    while True:
        print("""
        ===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
        1. Xem danh sách hồ sơ bệnh án
        2. Thêm hồ sơ bệnh nhân mới
        3. Cập nhật chẩn đoán theo Mã BN
        4. Báo cáo phân loại theo độ tuổi
        5. Thoát chương trình
        ================================================== 
        """)

        choice_input = input("Chọn chức năng (1-5): ").strip()
        
        if not choice_input.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue
            
        choice = int(choice_input)
        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case 1:
                display_records(patient_records)
            case 2:
                add_patient(patient_records)
            case 3:
                update_diagnosis(patient_records)
            case 4:
                generate_age_report(patient_records)