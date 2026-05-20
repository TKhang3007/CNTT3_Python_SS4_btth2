revenue_day = 0
number_of_days_to_reach_the_target = 0

for i in range(1, 8):
    input_revenue_day = int(input(f"Nhap doanh thu ngay {i}: "))

    revenue_day = revenue_day + input_revenue_day

    if input_revenue_day >= 5000000:
        number_of_days_to_reach_the_target += 1

average_revenue = revenue_day / 7

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {revenue_day} VND")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue:.0f} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5000000 VND): {number_of_days_to_reach_the_target} ngày")