# Khởi tạo biến
total_revenue = 0
target_days = 0

# Vòng lặp nhập doanh thu 7 ngày
for day in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {day}: "))
    
    # Cộng dồn doanh thu
    total_revenue += revenue
    
    # Kiểm tra ngày đạt mục tiêu
    if revenue >= 5000000:
        target_days += 1

# Tính doanh thu trung bình
average_revenue = total_revenue // 7

# In báo cáo
print("BAO CAO DOANH THU TUẦN RIKKEI STORE")
print("Tổng doanh thu cả tuần:", total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày:", average_revenue, "VND")
print("Số ngày đạt doanh thu mục tiêu (≥ 5,000,000 VND):", target_days, "ngày")

