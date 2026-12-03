# CHƯƠNG TRÌNH TRÍCH XUẤT DỮ LIỆU CHUỖI THỜI GIAN

# 1. Tạo danh sách
phien_giao_dich = [42000,42500,41800,43000,43500,44000,43800,44500,45000,46000]
# 2. Dùng slicing để trích xuất dữ liệu
phien_dau = phien_giao_dich[0:4] # Lấy 4 phiên đầu
phien_cuoi = phien_giao_dich[-4:] # Lấy 4 phiên cuối
phien_chan = phien_giao_dich[::2] # Lấy các phiên chẵn
gia_trung_binh = sum(phien_cuoi) / len(phien_cuoi) # Giá trị trung bình 4 phiên cuối

# 3. In kết quả

print(f"4 phiên đầu :{phien_dau}")
print(f"4 phiên cuối :{phien_cuoi}")
print(f"4 phiên chẵn :{phien_chan}")
print(f"Giá trị trung bình 4 phiên cuối :{gia_trung_binh:,.0f}VND")

# 4. So sánh giá trị trung bình 4 phiên cuối với tổng giá trị các phiên đầu
tong = sum(phien_giao_dich) # Tổng giá trị các phiên giao dịch
if gia_trung_binh > tong:
    print("Giá trị trung bình 4 phiên cuối cao hơn giá trị các phiên đầu")
elif gia_trung_binh < tong:
    print("Giá trị trung bình 4 phiên cuối thấp hơn giá trị các phiên đầu")
else:
    print("Giá trị trung bình 4 phiên cuối bằng giá trị các phiên đầu")
