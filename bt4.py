age = int(input("Nhập tuổi : "))
blood_pressure = int(input("Nhập huyết áp tâm thu : "))
blood_sugar = int(input("Nhập đường huyết : "))

if age > 0 and blood_pressure > 0 and blood_sugar > 0 :
    if age < 75 and (blood_pressure > 90 and blood_pressure < 140) and blood_sugar < 150 :
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else :
        print("TỪ CHỐI PHẪU THUẬT")
else :
    print("Dữ liệu nhập vào không hợp lệ")