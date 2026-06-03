grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print('--- BẢNG ĐIỂM HỌC SINH ---')
    print(f'{"Mã SV":<10} | {"Tên Học Sinh":<20} | {"Điểm Toán":<10} | {"Điểm Anh ":<10} | {"ĐTB":<10}')
    print('-----------------------------------------------------------------------')
    for student in book:
        math_score, english_score = student["info"]
        average = (math_score + english_score) / 2
        print(f'{student["id"]:<10} | {student["name"]:<20} | {math_score:<10} | {english_score:<10} | {average:<10.2f}')
    print('-----------------------------------------------------------------------')


def add_student(book):
    new_id = input("Nhập mã học sinh mới: ").strip()
    if any(student["id"] == new_id for student in book):
        print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
        return
    new_name = input("Nhập tên học sinh: ").strip()
    try:
        math_score = float(input("Nhập điểm Toán: ").strip())
        english_score = float(input("Nhập điểm Anh: ").strip())
    except ValueError:
        print("Lỗi: Điểm phải là một số. Vui lòng nhập lại.")
        return
    if not (0 <= math_score <= 10) or not (0 <= english_score <= 10):
        print("Lỗi: Điểm phải từ 0 đến 10. Vui lòng nhập lại.")
        return
    new_student = {
        "id": new_id,
        "name": new_name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    student_index = -1
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            student_index = i
            break
    if student_index == -1:
        print(f"Lỗi: Không tìm thấy học sinh với mã {student_id}.")
        return
    try:
        math_score = float(input("Nhập điểm Toán mới: ").strip())
        english_score = float(input("Nhập điểm Anh mới: ").strip())
    except ValueError:
        print("Lỗi: Điểm phải là một số. Vui lòng nhập lại.")
        return
    if not (0 <= math_score <= 10) or not (0 <= english_score <= 10):
        print("Lỗi: Điểm phải từ 0 đến 10. Vui lòng nhập lại.")
        return
    book[student_index]["info"] = (math_score, english_score)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    student_index = -1
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            student_index = i
            break
    if student_index == -1:
        print(f"Lỗi: Không tìm thấy học sinh với mã {student_id}.")
        return
    del book[student_index]
    print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")

while True:
    print('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
''')
    choice = int(input('Chọn chức năng (1-5): ').strip())
    match choice:
        case 1:
            display_grades(grade_book)
        case 2:
            add_student(grade_book)
        case 3:
            update_scores(grade_book)
        case 4:
            delete_student(grade_book)
        case 5:
            print('Thoát chương trình. Hẹn gặp lại!')
            break
        case _:
            print('Lựa chọn không hợp lệ')