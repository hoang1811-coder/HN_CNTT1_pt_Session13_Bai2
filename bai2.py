""" 
Lỗi vì : Python coi total_points là biến cục bộ vì có phép gán,
 nhưng biến này chưa được khởi tạo giá trị trước khi sử dụng nên phát sinh lỗi
 """
# code đúng
def add_reward_points(total_points, points_earned):
    return total_points + points_earned

total_points = 100

total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)