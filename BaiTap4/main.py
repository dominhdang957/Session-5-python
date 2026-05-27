branch = int(input("Nhập số lượng chi nhánh: "))

for i in range(1,branch + 1):
    print(f"\nChi nhánh {i}:")

    for j in range(1, 3):
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {j}: "))

            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            if student_count == 0:
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break

            if student_count >= 20:
                print(f"Chi nhánh {i} - Lớp {j}: Lớp học ổn định")
            else:
                print(f"Chi nhánh {i} - Lớp {j}: Lớp cần được nhắc nhở theo dõi")

            break