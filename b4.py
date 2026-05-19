# luong phan tich
# 1. Nhap lieu: Lay thong tin tu ban phim xoa khoang trang bien chu thanh chu thuong
# 2. Phan luong: Check can cap cuu truoc de khong bo sot ca nang
# 3. Vien phi: Check tuoi truoc roi moi check BHYT
# 4. In KQ: Xuat phieu kham va in log kiem tra kieu du lieu 

age = int(input("Nhap tuoi benh nhan: "))
systolic_bp = int(input("Nhap huyet ap tam thu: "))
blood_sugar = int(input("Nhap duong huyet: "))
if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("Khong duoc am")
elif age >= 75:
    print('Phai duoi  75 tuoi')
elif systolic_bp < 90 or systolic_bp > 140:
    print("phai nam trong gioi han an toan")
# kiểm tra đường huyết phải dưới 150
elif blood_sugar >= 150:
    print("phai duoi 150mg/dl")
# nếu đủng thì đủ điều kiện phẫu thuật
else:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")