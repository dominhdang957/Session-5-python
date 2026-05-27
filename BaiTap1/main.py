result = ""
for i in range(1,4):
    for j in range(1,4):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {i}, tháng {j} : "))
        result = result + f"Chi Nhánh {i}, tháng {j}: {revenue} Triệu đồng\n"

print(result)