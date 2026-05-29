# Dữ liệu ban đầu
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

# Phân tích lỗi:
# strip() không thay đổi trực tiếp chuỗi nên phải gán lại
# Dữ liệu được phân tách bằng dấu |
# split("-") là sai vì dấu - nằm trong PYTHON-01
# Khi tách sai, dữ liệu trong parts sẽ bị lệch và dễ gây lỗi
# Sau khi split("|"), dữ liệu còn khoảng trắng nên cần strip() từng phần
# amount là chuỗi nên cần đổi sang int để xử lý tiền đúng

# Sửa lỗi
transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# Hiển thị kết quả
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", format(amount, ","), "VND")
print("Trạng thái:", status)