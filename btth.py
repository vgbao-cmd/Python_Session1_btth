import random

name = input('Nhập tên bệnh nhân:') 
gender = input('Nhập giới tính bệnh nhân:(nam/nữ):')
year_of_born = int(input('Năm sinh:'))
phone = int(input('Số điện thoại:'))
email = input('Nhập email:')
symptom = input('Triệu chứng:')
cost = float(input('Chi phí:'))

#Tạo mã bệnh nhân tự động 
random_number = random.randint(100, 999)
patient_id = "BN" + str(year_of_born) + str(random_number)

print("\n========== THẺ BỆNH NHÂN ==========")
print("Mã bệnh nhân:", patient_id)
print("Tên bệnh nhân:", name)
print("Giới tính:", gender)
print("Năm sinh:", year_of_born)
print("Số điện thoại:", phone)
print("Email:", email)
print("Triệu chứng:", symptom)
print("Chi phí khám:", cost)
# Kiểm tra kiểu dữ liệu
print("\n========== KIỂU DỮ LIỆU ==========")
print("Tên bệnh nhân:", type(name))
print("Giới tính:", type(gender))
print("Năm sinh:", type(year_of_born))
print("Số điện thoại:", type(phone))
print("Email:", type(email))
print("Triệu chứng:", type(symptom))
print("Chi phí:", type(cost))
