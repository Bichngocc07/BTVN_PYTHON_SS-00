name = input("Nhập tên người: ")
sex = input("Nhập giới tính: ")
date = input("Nhập năm sinh: ")
phone = input("Nhập số điện thoại: ")
symptoms = input("Nhập triệu chứng ban đầu: ")
examination = input("Nhập chi phí khám: ")
# Eps kiểu
name = str(name)
examination = float(examination)

# Cach 1
ma_benh_nhan = "BN" + date + "456"

print("--- THẺ BỆNH NHÂN ---")
print("Mã BN : ")
print("Tên: " + name + str (type (name)) )
print("Gioiws tính: " + sex + str (type(sex)) )
print("Năm sinh: " , date)
print("Điện thoại: " + phone + str (type(phone)))
print("Email: ")
print("Triệu chứng: " + symptoms + str (type(symptoms)))
print("Chi phí: " , examination)
