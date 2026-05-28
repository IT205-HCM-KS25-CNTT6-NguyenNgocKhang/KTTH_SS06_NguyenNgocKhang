ton_kho = 100

while True:
    n = int(input("Nhập vào số lượng muốn xuất: "))

    if(n < 0):
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue
    elif n > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    else:
        ton_kho -= n
        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: {ton_kho}")
        break