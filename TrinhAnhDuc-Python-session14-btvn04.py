student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    """
    Tính điểm trung bình của sinh viên
    """
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def get_rank(avg_score):
    """
    Xếp loại học lực
    """
    if avg_score >= 8:
        return "Giỏi"
    elif avg_score >= 6.5:
        return "Khá"
    elif avg_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def display_grades(records):
    """
    Hiển thị bảng điểm và học lực
    """
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):
        average = calculate_average(student)
        rank = get_rank(average)

        print(
            f"{index}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )

    print("---------------------------")


def find_student_by_id(records, student_id):
    """
    Tìm sinh viên theo mã
    """
    for student in records:
        if student["student_id"] == student_id:
            return student

    return None


def input_valid_score():
    """
    Nhập điểm hợp lệ từ 0 đến 10
    """
    while True:
        try:
            score = float(input("Nhập điểm mới: "))

            if 0 <= score <= 10:
                return score

            print(
                "Điểm số không hợp lệ. "
                "Vui lòng nhập từ 0 đến 10!"
            )

        except ValueError:
            print(
                "Điểm số không hợp lệ. "
                "Vui lòng nhập từ 0 đến 10!"
            )


def update_student_score(records):
    """
    Cập nhật điểm thi sinh viên
    """

    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    student = find_student_by_id(records, student_id)

    if student is None:
        print(
            f"Không tìm thấy sinh viên mang mã "
            f"{student_id} trong hệ thống!"
        )
        return

    while True:
        subject = input(
            "Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "
        )

        if subject in ["1", "2", "3"]:
            break

        print("Lựa chọn môn học không hợp lệ!")

    score = input_valid_score()

    if subject == "1":
        student["math"] = score
        subject_name = "Toán"

    elif subject == "2":
        student["physics"] = score
        subject_name = "Lý"

    else:
        student["chemistry"] = score
        subject_name = "Hóa"

    print(
        f"Đã cập nhật điểm {subject_name} của sinh viên "
        f"'{student['name']}' thành {score}."
    )


def generate_report(records):
    """
    Báo cáo thống kê Đỗ/Trượt
    """

    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)

    passed = 0
    failed = 0

    for student in records:
        average = calculate_average(student)

        if average >= 5:
            passed += 1
        else:
            failed += 1

    passed_percent = (passed / total_students) * 100
    failed_percent = (failed / total_students) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(
        f"Số lượng qua môn (ĐTB >= 5.0): "
        f"{passed} sinh viên "
        f"(Chiếm {passed_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt (ĐTB < 5.0): "
        f"{failed} sinh viên "
        f"(Chiếm {failed_percent:.2f}%)"
    )
    print("----------------------")


def find_valedictorian(records):
    """
    Tìm sinh viên thủ khoa
    """

    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    highest_average = calculate_average(top_student)

    for student in records[1:]:
        average = calculate_average(student)

        if average > highest_average:
            highest_average = average
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(
        f"Điểm Trung Bình: "
        f"{highest_average:.2f}"
    )
    print(
        "Chúc mừng sinh viên đã đạt "
        "thành tích xuất sắc nhất khóa!"
    )
    print("--------------------------")


def display_menu():
    """
    Hiển thị menu
    """

    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")


def main():
    """
    Hàm điều khiển chương trình
    """

    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_grades(student_records)

            case "2":
                update_student_score(student_records)

            case "3":
                generate_report(student_records)

            case "4":
                find_valedictorian(student_records)

            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập lại!"
                )


# Chạy chương trình
main()