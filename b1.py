# ở bài này do biến được tạo trong vòng for nên mỗi lần lặp total_budget  sẽ bị set lại từ 0 nên cộng dồn với nó sẽ giữ lại giá trị của lần nhập cuối cùng
#lỗi ở đây là do khởi tạo biến trong vòng lặp for 
#sửa lại như sau
print (" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
# Khoi tạo chiếc hộp dựng tổng tiền
total_budget = 0

# Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):


    print ("Đang xử lý nhân viên số", employee_number)
    # Nhập mức Lương
    salary - int(input (" Nhập mức Lương (VNĐ): "))

    # Thuc hiện thao tác cộng don tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print ("= KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VNĐ")