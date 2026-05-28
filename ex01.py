# câu 1
n = int(input("Nhập vào số lượng tồn kho: "))

if n >= 50:
    print("Tình trạng: Hàng đầy kho")
elif n >= 10:
    print("Tình trạng: Mức an toàn")
else:
    print( "Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")