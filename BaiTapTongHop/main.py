
quantity_emp = int(input("Nhập số lượng nhân viên :"))

for i in range(quantity_emp):
    emp_name = input("Nhập tên nhân viên: ")
    day_work = int(input("Nhập số ngày làm việc: "))

    print('='* 60)
    for j in range(i +1):
        print(emp_name,":","*"  * day_work ,end="")
    print()
    if day_work >= 18:
        print("Làm việc chăm chỉ")
    elif day_work < 10:
        print('Làm việc ít.')
    elif day_work == 0:
        print("Nhân viên nghỉ toàn bộ tháng.")
    else: 
        print("Nhân viên làm việc bình thường.")
