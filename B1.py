# Tuple product_info ban đầu có bao nhiêu phần tử?
# Có 4 phần tử.
# Phần tử "SP001" đang nằm ở index nào?
# Nằm ở index 0.
# Vì sao dòng sau lấy sai mã sản phẩm? product_code = product_info[1]
# Trong Python, chỉ số (index) của tuple và list bắt đầu từ 0. Việc gọi index 1 sẽ lấy phần tử thứ hai (tên sản phẩm), chứ không phải phần tử đầu 
# tiên.
# Phần tử "Áo polo nam" đang nằm ở index nào?
# Nằm ở index 1.
# Vì sao dòng sau lấy sai tên sản phẩm? product_name = product_info[2]
# Index 2 trỏ tới phần tử thứ ba trong tuple là kích cỡ ("Size L"), không phải tên sản phẩm.
# Vì sao dòng sau gây lỗi? product_length = product_info.length()
# Kiểu dữ liệu tuple trong Python không có phương thức (method) .length(). Cố gọi phương thức không tồn tại sẽ sinh ra lỗi AttributeError.
# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# Cần sử dụng hàm tích hợp sẵn len().
# Vì sao dòng sau không hợp lệ? product_info[3] = 279000
# Tuple là kiểu dữ liệu bất biến (immutable). Khi đã được khởi tạo, bạn không thể thay đổi, thêm hoặc xóa các phần tử bên trong nó thông qua toán 
# tử gán.
# Tuple có cho phép sửa trực tiếp phần tử không?
# Tuyệt đối không.
# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# Cần tạo một tuple mới. Có thể thực hiện bằng cách cắt lát (slicing) các phần tử cần giữ lại từ tuple cũ và ghép nối (concatenate) với phần tử 
# mới chứa giá trị cập nhật. Một cách khác là ép kiểu (ép tuple về list, sửa trên list, rồi ép lại thành tuple).

product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info = product_info[:3] + (279000,)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)