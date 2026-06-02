# Hàm tính tổng tiền đơn hàng
# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    # sdung hàm để tính tiếp thì cần phải return
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
# Đặt sai giá trị cột giảm giá với phí giao hàng
order_total = calculate_final_price(100000, 0.1, 15000)


final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)