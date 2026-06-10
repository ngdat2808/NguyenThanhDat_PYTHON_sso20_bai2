# Dữ liệu từ API (Danh sách các bộ dữ liệu thô)
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Thiếu điểm MMR
    ("Optimus", 100, "N/A"),  # Lỗi dữ liệu: Điểm MMR là chữ
    ("Kiaya", 110, 2600)      # Dữ liệu chuẩn phía sau
]

# Hàm tính điểm thưởng RP theo công thức bài cho


def calculate_bonus(matches, mmr):
    # Ép kiểu mmr sang số nguyên int để thực hiện phép toán
    mmr_so_nguyen = int(mmr)
    bonus_rp = (matches * 10) + (mmr_so_nguyen * 0.5)
    return bonus_rp

# Hàm duyệt danh sách và in kết quả


def process_bonus_system(ds_tuyen_thu):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in ds_tuyen_thu:
        try:
            # Lấy thông tin từ tuple
            name = record[0]
            matches = record[1]
            # Dòng này có thể gây lỗi IndexError nếu tuple chỉ có 2 phần tử
            mmr = record[2]

            # Gọi hàm tính tiền thưởng
            # Hàm này có thể gây lỗi ValueError nếu biến mmr là chữ "N/A"
            bonus = calculate_bonus(matches, mmr)
            print("Tuyển thủ", name, "nhận được", bonus, "RP")

        except IndexError:
            # Xử lý khi tuple bị thiếu phần tử (như trường hợp của SofM)
            # Vì thiếu dữ liệu index 2 nhưng index 0 vẫn có, ta lấy record[0] làm tên
            tuyen_thu_loi = record[0]
            print(tuyen_thu_loi + ": Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  # Nhảy sang vòng lặp tiếp theo, không làm dừng chương trình

        except ValueError:
            # Xử lý khi không ép được kiểu từ chữ sang số (như trường hợp của Optimus)
            print(name + ": Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  # Tiếp tục chạy các tuyển thủ còn lại


# Chạy chương trình
process_bonus_system(player_records)
print("--- HOÀN TẤT ---")
