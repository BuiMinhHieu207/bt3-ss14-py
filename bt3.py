# ==========================================
# PHẦN 1: CÁC HÀM PHỤ TRỢ (HELPER FUNCTIONS)
# ==========================================

def validate_score(score_input):
    """Kiểm tra điểm đầu vào có phải là số hợp lệ từ 0-10 hay không."""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            print("Lỗi: Điểm phải nằm trong khoảng từ 0 đến 10.")
            return None
    except ValueError:
        print("Lỗi: Điểm phải là một con số hợp lệ (VD: 7, 8.5).")
        return None

def find_student_by_id(student_list, student_id):
    """Tìm kiếm học viên theo mã ID. Trả về index nếu thấy, ngược lại trả về None."""
    for index, student in enumerate(student_list):
        if student["id"] == student_id:
            return index
    return None

def get_rank(average_score):
    """Phân loại học lực dựa trên điểm trung bình."""
    if average_score < 5.0:
        return "Yếu"
    elif 5.0 <= average_score < 6.5:
        return "Trung bình"
    elif 6.5 <= average_score < 8.0:
        return "Khá"
    else:
        return "Giỏi"


# ==========================================
# PHẦN 2: CÁC HÀM CHỨC NÀNG CHÍNH
# ==========================================

def display_students(student_list):
    """Chức năng 1: Hiển thị danh sách học viên."""
    print("\n--- DANH SÁCH HỌC VIÊN ---")
    if not student_list:
        print("Danh sách học viên đang trống.")
        return
    
    for i, student in enumerate(student_list, 1):
        print(f"{i}. Mã: {student['id']} | Tên: {student['name']} | Toán: {student['math']} | Anh: {student['english']}")

def add_student(student_list):
    """Chức năng 2: Thêm học viên mới (Có xử lý Edge Cases)."""
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    
    # 1. Nhập và kiểm tra ID (Edge Case 1: Trùng ID)
    while True:
        student_id = input("Nhập mã học viên: ").strip()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue
        if find_student_by_id(student_list, student_id) is not None:
            print("Lỗi: Mã học viên đã tồn tại. Vui lòng nhập mã khác!")
        else:
            break

    # 2. Nhập và chuẩn hóa tên (Edge Case 4: Tên rỗng/khoảng trắng)
    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if not name:
            print("Tên học viên không được để trống hợp lệ!")
        else:
            break

    # 3. Nhập và kiểm tra điểm Toán (Edge Case 2)
    while True:
        math_score = validate_score(input("Nhập điểm Toán: "))
        if math_score is not None:
            break

    # 4. Nhập và kiểm tra điểm Anh (Edge Case 2)
    while True:
        english_score = validate_score(input("Nhập điểm Tiếng Anh: "))
        if english_score is not None:
            break

    # Lưu vào danh sách
    new_student = {
        "id": student_id,
        "name": name,
        "math": math_score,
        "english": english_score
    }
    student_list.append(new_student)
    print("\n[Thêm học viên thành công!]")

def update_score(student_list):
    """Chức năng 3: Cập nhật điểm theo ID."""
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    student_id = input("Nhập mã học viên cần cập nhật: ").strip()
    
    index = find_student_by_id(student_list, student_id)
    if index is None:
        print("Lỗi: Không tìm thấy mã học viên này trong hệ thống!")
        return

    print(f"Đang cập nhật điểm cho học viên: {student_list[index]['name']}")
    
    while True:
        new_math = validate_score(input("Nhập điểm Toán mới: "))
        if new_math is not None:
            student_list[index]['math'] = new_math
            break
            
    while True:
        new_english = validate_score(input("Nhập điểm Tiếng Anh mới: "))
        if new_english is not None:
            student_list[index]['english'] = new_english
            break

    print("\n[Cập nhật điểm thành công!]")

def evaluate_students(student_list):
    """Chức năng 4: Đánh giá học lực."""
    print("\n--- ĐÁNH GIÁ HỌC LỰC ---")
    if not student_list:
        print("Danh sách học viên đang trống.")
        return
        
    for student in student_list:
        avg = (student['math'] + student['english']) / 2
        rank = get_rank(avg)
        print(f"Mã: {student['id']} | Tên: {student['name']} | ĐTB: {avg:.1f} | Xếp loại: {rank}")


# ==========================================
# PHẦN 3: LUỒNG CHÍNH CỦA CHƯƠNG TRÌNH (MAIN FLOW)
# ==========================================

def main():
    # Database mô phỏng bằng mảng (list of dicts)
    students = []
    
    while True:
        print("\n" + "="*35)
        print("HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI")
        print("="*35)
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã")
        print("4. Đánh giá học lực")
        print("5. Thoát chương trình")
        print("="*35)
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
        
        if choice == '1':
            display_students(students)
        elif choice == '2':
            add_student(students)
        elif choice == '3':
            update_score(students)
        elif choice == '4':
            evaluate_students(students)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống! Hẹn gặp lại.")
            break
        else:
            # Edge Case 3: Nhập sai menu
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")

# Điểm bắt đầu của chương trình
if __name__ == "__main__":
    main()
