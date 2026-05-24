patient_name = input("Tên bệnh nhân: ")
year_bith_day = int(input("Năm sinh: "))
sick_day = int(input("Số ngày bị bệnh: "))
temperature = float(input("Nhiệt độ cơ thể (độ C): "))
hospital_fee = int(input("Chi phí khám: "))

age = 2026 - year_bith_day
surcharge = 0.1 * hospital_fee
total_cost = surcharge + hospital_fee

expense = "Cao" if total_cost > 500000 else "Thấp"

if temperature > 38 and sick_day > 3:
    triage = "Nguy hiểm"
    if age > 60 :
        priority_level = "Cấp cứu"
    else :
        priority_level = "Ưu tiên cao"
elif temperature > 38 :
    triage = "Sốt cao"
    priority_level = "Bình thường"
elif temperature > 37.5 :
    triage = "Sốt nhẹ"
    priority_level = "Bình thường"
else:
    triage = "Bình thường"
    priority_level = "Bình thường"

if patient_name.strip() == "":
    print("Tên không hợp lệ.")
elif 2026 < year_bith_day < 1990 :
    print("Năm sinh không hợp lệ.")
elif sick_day < 0:
    print("Số ngày bị bệnh không hợp lệ.")
elif 45 < temperature < 30 :
    print("Nhiệt độ không hợp lệ.")
elif hospital_fee <= 0 :
    print("Chi phí khám không hợp lệ.")
else :
    print(" ")
    print("--- KẾT QUẢ ---")
    print("Tên: ",patient_name)
    print("Tuổi: ",age)
    print("Nhiệt độ: ",temperature)
    print("Số ngày bị bệnh: ",sick_day)
    print(" ")
    print("Tình trạng: ",triage)
    print("Mức độ ưu tiên: ",priority_level)
    print(" ")
    print("Tổng chi phí: ",total_cost)
    print("Mức chi phí: ",expense)
