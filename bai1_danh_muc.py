# CHƯƠNG TRÌNH PHÂN TÍCH DANH MỤC ĐẦU TƯ

# 1. Tạo danh sách

thang = [150000000,162000000,158000000,170000000,175000000,180000000]
# 2. Dùng hàm built-in
tong = sum(thang) # sum : tính tổng
trung_binh = sum(thang) / len(thang) # len : đếm số phần tử
cao_nhat = max(thang) # max : giá trị cao nhất
tang_truong = thang[-1] - thang[0] 
# 3. In kết quả
print(f"Tổng :{tong}VND")
print(f"Giá trị tài sản trung bình :{trung_binh:,.0f}VND")
print(f"Tài sản cao nhất :{cao_nhat}VND")
print(f"Tăng trưởng:{tang_truong}")