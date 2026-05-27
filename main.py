# Mã số may mắn của hệ thống
ma_so_may_man = 79

# Biến kiểm tra trạng thái thắng
doan_dung = False

# Vòng lặp cho tối đa 5 lượt đoán
for luot in range(1, 6):
    du_doan = int(input(f"Lượt đoán {luot} - Nhập số của bạn: "))

    # Kiểm tra kết quả đoán
    if du_doan == ma_so_may_man:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        doan_dung = True
        break
    elif du_doan < ma_so_may_man:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

# Nếu người chơi hết lượt mà chưa đoán đúng
if not doan_dung:
    print("=> Bạn đã hết 5 lượt đoán. Chúc may mắn lần sau!")

print("--- TRÒ CHƠI KẾT THÚC ---")