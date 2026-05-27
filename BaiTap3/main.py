while True :
    class_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))
    chair_count = int(input("Nhập số hàng ghế của từng phòng: "))
    chair_in_row = int(input("Nhập số ghế trên mỗi hàng: "))

    if class_count <= 0:
        print("Số lượng phòng học không hợp lệ!!")
        break
    elif chair_count <= 0 or chair_in_row <= 0:
        print("Dữ liệu không hợp lệ bỏ qua phòng này ")
        break
    elif chair_count > 10 or chair_in_row > 10:
        print("Phòng quá lớn, Dừng nhập dữ liệu.")
        break
    else:
        for k in range(1,class_count + 1):
            print()
            for i in range(1,chair_count + 1):
                for j in range(1,chair_in_row + 1):
                   print("*", end=" ")
                print()