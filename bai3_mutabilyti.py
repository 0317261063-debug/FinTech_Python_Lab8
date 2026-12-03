#   CHƯƠNG TRÌNH SỬA LỖI DỮ LIỆU VÀ PHÁT TÍN HIỆU CẢNH BÁO

# 1. Tạo danh sách
vnm_prices = [68000,68500,0,69000,70000]

vnm_prices[2] = 68200 # Áp dụng mutability : 0 => 68200
vnm_prices[-2:] = [69500 , 71000] # Thay 2 phiên cuối thành 69500 và 71000
# 2. In ra danh sách đã sửa lỗi
print(vnm_prices)
# Dùng if và else đã kiểm tra giá phiên cuối 
if vnm_prices[-1] >= 70000:
    print("CẢNH BÁO: giá đã đạt mục tiêu chốt lời")
else:
    print("TIẾP TỤC NẮM GIỮ")
