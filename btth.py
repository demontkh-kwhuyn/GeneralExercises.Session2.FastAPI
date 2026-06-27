from fastapi import FastAPI, HTTPException, status

# 1. KHỞI TẠO ỨNG DỤNG FASTAPI
# Tạo instance app và cấu hình tiêu đề hiển thị trên Swagger UI
app = FastAPI(title="Hệ thống Quản lý Khóa học - Rikkei Education")

# 2. DỮ LIỆU MẪU (MOCK DATA)
# Đảm bảo có ít nhất 3 khóa học mẫu theo đúng ràng buộc kỹ thuật của đề bài
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "JS201",
        "name": "JavaScript Advanced",
        "level": "intermediate",
        "price": 2500000
    }
]


@app.get("/health", tags=["Hệ thống"])
def health_check():
    """
    Endpoint dùng để kiểm tra xem hệ thống API có đang hoạt động bình thường hay không.
    """
    # Trả về đúng cấu trúc JSON mong muốn: {"message": "API is running"}
    return {"message": "API is running"}



@app.get("/courses", tags=["Khóa học"])
def get_all_courses():
    """
    Endpoint trả về toàn bộ danh sách khóa học hiện có trong hệ thống.
    """
    # Trả về trực tiếp list 'courses' chứa tất cả các dictionary khóa học
    return courses


@app.get("/courses/{course_id}", tags=["Khóa học"])
def get_course_detail(course_id: int):
    """
    Endpoint lấy thông tin chi tiết của một khóa học dựa vào course_id truyền trên URL Path.
    Có xử lý các trường hợp bẫy dữ liệu đầu vào và không tìm thấy kết quả.
    """
    
    # BẪY DỮ LIỆU 1: Kiểm tra nếu course_id <= 0 (Dữ liệu đầu vào không hợp lệ)
    if course_id <= 0:
        # Sử dụng HTTPException để trả về lỗi 400 (Bad Request) cùng thông báo phù hợp
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID khóa học không hợp lệ. ID phải là một số nguyên dương lớn hơn 0!"
        )
        
    # TIẾN HÀNH TÌM KIẾM: Duyệt qua danh sách để tìm khóa học trùng ID
    # Cách làm: Dùng vòng lặp for duyệt từng course trong list courses
    for course in courses:
        if course["id"] == course_id:
            # Nếu tìm thấy, trả về ngay lập tức thông tin chi tiết của khóa học đó
            return course
            
    # BẪY DỮ LIỆU 2: Nếu đã duyệt hết vòng lặp mà không tìm thấy khóa học nào trùng ID
    # Trả về lỗi 404 (Not Found) theo đúng yêu cầu đề bài
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Không tìm thấy khóa học nào có ID bằng {course_id}."
    )