# 1. Phân tích và đề xuất giải pháp
# input: 
    # - Mã bệnh nhân: kiểu dữ liệu str
    # - Nhiệt độ cơ thể: kiểu dữ liệu float
    # - Nhịp tim: Kiểu dữ liệu int
# output:
    # - Giải pháp 1: Ép kiểu ngần định: Do python tự định nghĩa
    # - Giải pháp 2: Ép kiểu tường minh: Do lập trình viên tự định nghĩa

# So sánh: 
    # - Số lượng biến cần dùng: 
        # + Giải pháp 1 sẽ cần dùng nhiều bộ nhớ hơn do python phải tự
        # định nghĩa kiểu dữ liệu
        # + Giải pháp 2 do lập trình viên tự định nghĩa nên python sẽ hiểu 
        # luôn là kiểu dữ liệu đấy nên sẽ tốn ít bộ nhớ hơn
    # - Độ ngắn gọn:
        # + Giải pháp 1: ngắn gọn hơn
        # + Giải pháp 2: Dài hơn
    # - Khả năng debug
        # + Giải pháp 1: Khó debug
        # + Giải pháp 2: Dế debug
# Chốt lựa chọn: Giải pháp 2: Lập trình viên định nghĩa kiểu dữ liệu

# 2. Triển khai code 
# KẾT QUẢ CHUẨN HÓA DỮ LIỆU
# Mã bệnh nhân: BN999
# Nhiệt độ cơ thể: 37.5 độ C
# - Kiểu dữ liệu hệ thống ghi nhận:
# <class 'float'>
# Nhịp tim: 85 nhịp/phút
# - Kiểu dữ liệu hệ thống ghi nhận:
# <class 'int'>
# Thông báo: Dữ liệu hợp lệ. Màn hình Monitor dã sẵn sàng kết nối!
patient_code = input('Nhập vào mã bệnh nhân: ')
temperature = float(input('Nhập vào nhiệt độ cơ thể bệnh nhân: '))
heart_rate = int(input('Nhập vào nhịp tim của bệnh nhân: '))

print('KẾT QUẢ CHUẨN HÓA DỮ LIỆU')
print(f'Mã bệnh nhân: {patient_code} độ C')
print(f'- Kiểu dữ liệu ghi nhận {type(temperature)}')
print(f'Nhịp tim: {heart_rate} nhịp/phút')
print(f'- Kiểu dữ liệu ghi nhận {type(heart_rate)}')