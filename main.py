class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name

        # Đổi từ points thành __points để kích hoạt cơ chế Name Mangling và tăng tính đóng gói
        self.__points = 0
        # Gọi setter để kiểm tra dữ liệu đầu vào
        self.points = points

    # Cho phép các phần khác của chương trình xem số điểm nhưng không truy cập trực tiếp
    @property
    def points(self):
        return self.__points

    # Chỉ chấp nhận số nguyên >= 0
    # Nếu dữ liệu không hợp lệ sẽ từ chối cập nhật
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    # Đây là hàm tiện ích, không sử dụng self nên cần chuyển thành Static Method
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# Tạo thẻ thành viên
card1 = MemberCard("Le Van C", 100)
# Hệ thống phải từ chối vì điểm không được âm
card1.points = -50
result = MemberCard.is_eligible_for_voucher(250000)

print("\n=== THÔNG TIN THẺ THÀNH VIÊN ===")
print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")

print("\n=== KIỂM TRA VOUCHER ===")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")