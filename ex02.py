total_bad_product = 0

while True:
    n = int(input("Nhập vào số đơn hàng lỗi: "))
    if(n == -1):
        print("Đã thống kê xong!")
        break
    else:
        total_bad_product += n

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_bad_product}")
