name = str(input("Nhập tên BN: "))
birth_year = int(input("Nhập năm sinh BN: "))
sick_days = int(input("Nhập số ngày bệnh BN: "))
temperature = float(input("Nhập nhiệt độ cơ thể BN: "))
price = int(input("Nhập chi phí khám: "))

if(name == ""):
    print(f"Tên không được để trống")

if(birth_year < 1900 or birth_year > 2026):
    print(f"Năm sinh không hợp lệ")

if(sick_days < 0):
    print(f"Số ngày bệnh không hợp lệ")

if(temperature < 30 or temperature > 45):
    print(f"Nhiệt độ không hợp lệ")

if(price < 0):
    print(f"Chi phí khám không hợp lệ")

age  = 2026 - birth_year
surcharge = price * 10/100
total_price = surcharge + price

if(temperature > 38 and sick_days > 3):
    priority = "Nguy hiểm"
elif (temperature > 38):
    priority = "Sốt cao"
elif (temperature > 37.5):
    priority = "Sốt nhẹ"
else:
    priority = "Bình thường"
 
if( priority == "Nguy hiểm"):
    if(age > 60):
        status = "Cấp cứu"
    else:
        status = "Ưu tiên cao"
else:
    status = "Bình thường"

if(total_price >  500000):
    noti = "Cao"
else:
    noti = "Thấp"

print(f"Kết quả")
print(f"Tên : {name}")
print(f"Tuổi : {age}")
print(f"Nhiệt độ : {temperature}C")
print(f"Số ngày bệnh : {sick_days}")
print(f"\n")
print(f"Tình trạng : { priority}")
print(f"Mức độ ưu tiên : {status}")
print(f"\n")
print(f"Tổng chi phí: {total_price}")
print(f"Mức độ chi phí : {noti}")