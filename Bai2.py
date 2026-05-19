# Toán tử sai: Sử dụng sai toán tử or (hoặc), sửa lại đúng phải là toán tử and (và).
# Trace code: Tuổi 16 > 18 (Sai), Cân nặng 55 > 50 (Đúng)  False or True ra True nên hệ thống báo đủ điều kiện (Sai thực tế).
# Khác biệt: and chỉ đúng khi tất cả cùng đúng; còn or chỉ cần 1 cái đúng là cả biểu thức đúng.

print(" --- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))


if donor_age > 18 and donor_weight >50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

