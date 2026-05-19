print("===== SÀNG LỌC TIỀN PHẪU THUẬT =====")

age = int(input("Nhập tuổi bệnh nhân: "))
systolic = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))

if age < 0 or systolic < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age < 75 and 90 <= systolic <= 140 and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")