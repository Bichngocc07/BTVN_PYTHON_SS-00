name = input("Nhập họ và tên bệnh nhân: ")
patient = input("Nhập mã bệnh án: ")
assignment = input("Nhập Khoa/Phòng khám chỉ định: ")
temperature = input("Nhập nhiệt độ cơ thể: ")
heart = input("Nhập nhịp tim: ") 

print(f"Bệnh nhân : {name} - Mã BA : {patient} - Chuyển tới : {assignment}")


assignment = float (assignment)
heart = int (heart)

print("--- KẾT QUẢ CHUẨN ĐOÁN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân : " , patient)
print("Nhiệt độ cơ thể : " , temperature)
print("=> Kiểu dữ liệu được hệ thống ghi nhận : " , type(assignment))
print("Nhịp tim : " , heart)
print("=> Kiểu dữ liệu được ghi nhận : " , type(heart))
print("--------------------------------------")
print("Thông báo : Dữ liệu hợp lệ . Màn hình Monitor đã sẵn sàng kết nối")