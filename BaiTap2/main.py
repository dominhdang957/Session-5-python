branch_count = int(input("Nhập só lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for i in range(1,branch_count + 1):
    print("Chi nhánh ", i)
    total_student = 0
    for j in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên của lớp {j} : "))
        total_student += student_count
    print(f"Chi nhánh {i} : {total_student} học viên")