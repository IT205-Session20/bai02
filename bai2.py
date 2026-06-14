data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    """
    Hàm tính toán tiền thưởng RP.
    Sẽ ném ra ValueError nếu mmr không thể ép kiểu thành số nguyên.
    """
    return (matches * 10) + (int(mmr) * 0.5)

def process(player_records):
    print("BẢNG TÍNH THƯỞNG RP")
    
    for record in player_records:
        # Lấy tên tuyển thủ (luôn có ở index 0)
        name = record[0]
        
        try:
            # Cố gắng lấy dữ liệu số trận và MMR
            matches = record[1]
            mmr = record[2] 
            
            # Tính toán và in kết quả
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            # Bắt lỗi khi tuple bị thiếu phần tử thứ 3 (index 2)
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            # Bắt lỗi khi hàm int() không thể ép kiểu chữ thành số
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


process(data)