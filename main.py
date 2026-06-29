# Input của bài toán là gì?

# Input gồm:

# Một request HTTP:

# GET /students/active
# Danh sách sinh viên:
# students = [
#     {"id": 1, "name": "An", "status": "active"},
#     {"id": 2, "name": "Binh", "status": "inactive"},
#     {"id": 3, "name": "Cuong", "status": "active"},
#     {"id": 4, "name": "Dung", "status": "pending"}
# ]

# API này không nhận tham số từ người dùng (không có path parameter, query parameter hay request body), mà chỉ sử dụng danh sách students có sẵn để xử lý.

# 2. Output mong muốn là gì?

# API cần trả về dữ liệu ở định dạng JSON gồm hai trường:

# message: Thông báo kết quả.
# data: Danh sách sinh viên đang học.

# 3. Điều kiện nào dùng để xác định sinh viên đang học?

# Một sinh viên được xem là đang học khi:

# student["status"] == "active"

# Nghĩa là chỉ những sinh viên có trường status bằng "active" mới được đưa vào danh sách kết quả.

# 4. Các bước xử lý API GET /students/active

# Bước 1: Client gửi request

# GET /students/active

# ↓

# Bước 2: FastAPI định tuyến request đến endpoint

# @app.get("/students/active")

# ↓

# Bước 3: Duyệt toàn bộ danh sách students.

# ↓

# Bước 4: Kiểm tra từng sinh viên:

# student["status"] == "active"
# Nếu đúng → thêm vào danh sách kết quả.
# Nếu sai → bỏ qua.

# ↓

# Bước 5: Sau khi duyệt xong:

# Nếu danh sách kết quả rỗng → trả về:
# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# Nếu có dữ liệu → trả về:
# {
#     "message": "Lấy danh sách sinh viên đang học thành công",
#     "data": [...]
# }

# ↓

# Bước 6: FastAPI tự động chuyển dữ liệu Python (dict/list) thành JSON và gửi về cho client.
from fastapi import FastAPI
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

app = FastAPI()

@app.get("/students/active")
def list_student():
    flag = True
    student = []
    for std in students:
        if std["status"] == "active":
            flag = False
            student.append(std)
    if flag:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    return {
        "message": "Danh sách sinh viên đang học",
        "data": student
    }
    
print(list_student())