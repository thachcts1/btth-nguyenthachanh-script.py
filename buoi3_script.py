




























































# # Ví dụ:
# # Bài toán:
# # Cho người dùng nhập vào cân nặng (kg) của bản thân
# # Cho người dùng nhập vào chiều cao (m) của bản thân

# # Tiến hành tính toán chỉ số BMI
# # Sau đó dựa vào bảng phân loại BMI, tiến hành hiển thị
# # ra các lời nhắn cụ thể
# # - Gầy
# # - Bình thường
# # - Tiền Béo phì
# # - Béo phì cấp 1
# # - Béo phì cấp 2
# # - Béo phì cấp 3

# weigh = float(input("Nhập cân nặng: "))
# height = float(input("Nhập chiều cao: "))


# bmi = weigh / height ** 2)


# print("Chỉ số BMI của bạn là:", round(bmi, 2))


# if bmi < 18.5:
#     print("Bạn thuộc loại: Gầy")
# elif bmi < 25:
#     print("Bạn thuộc loại: Bình thường")
# elif bmi < 30:
#     print("Bạn thuộc loại: Tiền béo phì")
# elif bmi < 35:
#     print("Bạn thuộc loại: Béo phì cấp 1")
# elif bmi < 40:
#     print("Bạn thuộc loại: Béo phì cấp 2")
# else:
#     print("Bạn thuộc loại: Béo phì cấp 3")



day = int(input("Nhập ngày sinh: "))
month = int(input("Nhập tháng sinh: "))

if month < 1 or month > 12:
    print("Tháng không hợp lệ")

elif day < 1 or day > 31:
    print("Ngày không hợp lệ")

else:
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        print("Bạn thuộc cung Bạch Dương")

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        print("Bạn thuộc cung Kim Ngưu")

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        print("Bạn thuộc cung Song Tử")

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        print("Bạn thuộc cung Cự Giải")

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        print("Bạn thuộc cung Sư Tử")

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        print("Bạn thuộc cung Xử Nữ")

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        print("Bạn thuộc cung Thiên Bình")

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        print("Bạn thuộc cung Bọ Cạp")

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        print("Bạn thuộc cung Nhân Mã")

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        print("Bạn thuộc cung Ma Kết")

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        print("Bạn thuộc cung Bảo Bình")

    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        print("Bạn thuộc cung Song Ngư")

    else:
        print("Ngày sinh không hợp lệ")









        n = int(input("Nhập số n: "))

# Khởi tạo
A = 0
B = 0
C = 0


for i in range(1, n + 1):
    A += i
    B += i ** 2


for i in range(1, n):
    C += 1 / (i * (i + 1))


print("A =", A)
print("B =", B)
print("C =", C)