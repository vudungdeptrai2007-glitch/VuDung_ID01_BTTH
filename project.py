import json
import os

FILE_NAME = "data.json"

players = []


def tinh_diem_va_danh_hieu(player):
    player["diem_thanh_tich"] = (player["ban_thang"] * 2) + player["kien_tao"]

    if player["diem_thanh_tich"] > 40:
        player["danh_hieu"] = "Vàng"
    elif player["diem_thanh_tich"] > 20:
        player["danh_hieu"] = "Bạc"
    else:
        player["danh_hieu"] = "Đồng"


def luu_file():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(players, f, ensure_ascii=False, indent=4)


def doc_file():
    global players

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump([], f)

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        try:
            players = json.load(f)
        except:
            players = []

    print("Đã nạp dữ liệu thành công.")


def hien_thi():
    if not players:
        print("Danh sách trống.")
        return

    print("-" * 100)
    print(
        f"{'Mã CT':<10}{'Tên cầu thủ':<20}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu':<10}"
    )
    print("-" * 100)

    for p in players:
        print(
            f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}"
        )


def them_cau_thu():
    ma_ct = input("Nhập mã cầu thủ: ").strip()

    for p in players:
        if p["ma_ct"].lower() == ma_ct.lower():
            print("Mã cầu thủ đã tồn tại.")
            return

    ten_ct = input("Nhập tên cầu thủ: ").strip()

    try:
        so_tran = int(input("Nhập số trận: "))
        ban_thang = int(input("Nhập bàn thắng: "))
        kien_tao = int(input("Nhập kiến tạo: "))
    except:
        print("Dữ liệu không hợp lệ.")
        return

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Các chỉ số phải >= 0.")
        return

    player = {
        "ma_ct": ma_ct,
        "ten_ct": ten_ct,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": 0,
        "danh_hieu": ""
    }

    tinh_diem_va_danh_hieu(player)

    players.append(player)
    luu_file()

    print("Thêm cầu thủ thành công.")


def cap_nhat():
    ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").strip()

    for p in players:
        if p["ma_ct"].lower() == ma_ct.lower():
            try:
                p["ban_thang"] = int(input("Nhập bàn thắng mới: "))
                p["kien_tao"] = int(input("Nhập kiến tạo mới: "))
            except:
                print("Dữ liệu không hợp lệ.")
                return

            if p["ban_thang"] < 0 or p["kien_tao"] < 0:
                print("Các chỉ số phải >= 0.")
                return

            tinh_diem_va_danh_hieu(p)
            luu_file()

            print("Cập nhật thành công.")
            return

    print("Không tìm thấy cầu thủ.")


def xoa_cau_thu():
    ma_ct = input("Nhập mã cầu thủ cần xóa: ").strip()

    for p in players:
        if p["ma_ct"].lower() == ma_ct.lower():
            xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ").lower()

            if xac_nhan == "y":
                players.remove(p)
                luu_file()
                print("Xóa thành công.")
            else:
                print("Đã hủy xóa.")
            return

    print("Không tìm thấy cầu thủ.")


def tim_kiem():
    lua_chon = input("1. Tìm theo mã\n2. Tìm theo tên\nChọn: ")

    ket_qua = []

    if lua_chon == "1":
        ma = input("Nhập mã cầu thủ: ").lower()

        for p in players:
            if p["ma_ct"].lower() == ma:
                ket_qua.append(p)

    elif lua_chon == "2":
        ten = input("Nhập tên cầu thủ: ").lower()

        for p in players:
            if ten in p["ten_ct"].lower():
                ket_qua.append(p)

    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not ket_qua:
        print("Không tìm thấy cầu thủ.")
        return

    print("-" * 100)
    print(
        f"{'Mã CT':<10}{'Tên cầu thủ':<20}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu':<10}"
    )
    print("-" * 100)

    for p in ket_qua:
        print(
            f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}"
        )


def sap_xep():
    print("1. Theo điểm thành tích giảm dần")
    print("2. Theo bàn thắng giảm dần")

    chon = input("Chọn: ")

    if chon == "1":
        players.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
    elif chon == "2":
        players.sort(key=lambda x: x["ban_thang"], reverse=True)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    luu_file()
    hien_thi()


def thong_ke_danh_hieu():
    vang = 0
    bac = 0
    dong = 0

    for p in players:
        if p["danh_hieu"] == "Vàng":
            vang += 1
        elif p["danh_hieu"] == "Bạc":
            bac += 1
        else:
            dong += 1

    print(f"Vàng: {vang}")
    print(f"Bạc: {bac}")
    print(f"Đồng: {dong}")


def thong_ke_so_luong_theo_danh_hieu():
    ket_qua = {}

    for p in players:
        danh_hieu = p["danh_hieu"]

        if danh_hieu not in ket_qua:
            ket_qua[danh_hieu] = 1
        else:
            ket_qua[danh_hieu] += 1

    for k, v in ket_qua.items():
        print(f"{k}: {v}")


def nhieu_it_danh_hieu():
    if not players:
        print("Danh sách trống.")
        return

    max_diem = max(players, key=lambda x: x["diem_thanh_tich"])["diem_thanh_tich"]
    min_diem = min(players, key=lambda x: x["diem_thanh_tich"])["diem_thanh_tich"]

    print("\nCầu thủ có thành tích cao nhất:")
    for p in players:
        if p["diem_thanh_tich"] == max_diem:
            print(
                f"{p['ma_ct']} - {p['ten_ct']} - {p['diem_thanh_tich']} điểm - {p['danh_hieu']}"
            )

    print("\nCầu thủ có thành tích thấp nhất:")
    for p in players:
        if p["diem_thanh_tich"] == min_diem:
            print(
                f"{p['ma_ct']} - {p['ten_ct']} - {p['diem_thanh_tich']} điểm - {p['danh_hieu']}"
            )


while True:
    print("\n===== QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ nhiều và ít thành tích nhất")
    print("0. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        doc_file()
        hien_thi()

    elif choice == "2":
        them_cau_thu()

    elif choice == "3":
        cap_nhat()

    elif choice == "4":
        xoa_cau_thu()

    elif choice == "5":
        tim_kiem()

    elif choice == "6":
        sap_xep()

    elif choice == "7":
        thong_ke_danh_hieu()

    elif choice == "8":
        thong_ke_so_luong_theo_danh_hieu()

    elif choice == "9":
        nhieu_it_danh_hieu()

    elif choice == "0":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")