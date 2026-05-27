while True:
    print("\n===== MENU CHÍNH =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn của bạn (1-3): ")

    if lua_chon == "1":
        so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))
        while so_chi_nhanh < 1:
            print("Số chi nhánh phải lớn hơn 0. Vui lòng nhập lại.")
            so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

        danh_sach_chi_nhanh = []

        for i in range(1, so_chi_nhanh + 1):
            print(f"\nChi nhánh {i}:")

            so_lop = int(input(f"  Nhập số lớp học của chi nhánh {i}: "))
            while so_lop < 1:
                print("Số lớp phải lớn hơn 0. Vui lòng nhập lại.")
                so_lop = int(input(f"  Nhập số lớp học của chi nhánh {i}: "))

            danh_sach_lop = []
            tong_hoc_vien = 0

            for j in range(1, so_lop + 1):
                so_hoc_vien = int(input(f"  Nhập số học viên lớp {j}: "))
                while so_hoc_vien < 0:
                    print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    so_hoc_vien = int(input(f"  Nhập số học viên lớp {j}: "))

                danh_sach_lop.append(so_hoc_vien)
                tong_hoc_vien += so_hoc_vien

            danh_sach_chi_nhanh.append({
                "thu_tu": i,
                "danh_sach_lop": danh_sach_lop,
                "tong": tong_hoc_vien
            })

            print(f"  => Tổng học viên chi nhánh {i}: {tong_hoc_vien}")

        chi_nhanh_cao_nhat = danh_sach_chi_nhanh[0]
        for chi_nhanh in danh_sach_chi_nhanh:
            if chi_nhanh["tong"] > chi_nhanh_cao_nhat["tong"]:
                chi_nhanh_cao_nhat = chi_nhanh

        print(f"\nChi nhánh có tổng học viên cao nhất: Chi nhánh {chi_nhanh_cao_nhat['thu_tu']} ({chi_nhanh_cao_nhat['tong']} học viên)")

        print("\nCác lớp có sĩ số dưới 10 học viên:")
        co_lop_duoi_10 = False
        for chi_nhanh in danh_sach_chi_nhanh:
            for j in range(len(chi_nhanh["danh_sach_lop"])):
                so_hoc_vien = chi_nhanh["danh_sach_lop"][j]
                if so_hoc_vien < 10:
                    print(f"  Chi nhánh {chi_nhanh['thu_tu']} - Lớp {j + 1}: {so_hoc_vien} học viên")
                    co_lop_duoi_10 = True

        if co_lop_duoi_10 == False:
            print("  Không có lớp nào có sĩ số dưới 10 học viên.")

    elif lua_chon == "2":
        print("\n--- Hướng dẫn sử dụng ---")
        print("1. Chọn chức năng 1 để nhập dữ liệu điểm danh.")
        print("2. Nhập số chi nhánh, số lớp mỗi chi nhánh, số học viên mỗi lớp.")
        print("3. Số học viên phải >= 0. Nếu nhập số âm hệ thống yêu cầu nhập lại.")
        print("4. Hệ thống hiển thị: tổng học viên, chi nhánh cao nhất, lớp dưới 10.")

    elif lua_chon == "3":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 3.")