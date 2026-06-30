""" 
PHẦN 1 
1. INPUT CỦA BÀI LÀ 
    full_name, email, age, course, phone
2. OUTPUT 
    NẾU THIẾU TRƯỜNG EMAIL 
    => THÌ PHẢI THÔNG BÁO LÀ KHÔNG ĐƯỢC THÊM HỌC VIÊN
    NẾU EMAIL SAI ĐỊNH DẠNG
    => THÔNG BÁO LỖI EMAIL SAI ĐỊNH DẠNG
    NẾU EMAIL ĐÃ TỒN TẠI 
    => Email đã tồn tại trong hệ thống
    2. ĐỀ XUẤT 2 GIẢI PHÁP
    CÁCH THỨ NHẤT: SỬ DỤNG THƯ VIỆN Pydantic ĐỂ LẤY DỮ LIỆU HỢP LỆ CỦA EMAIL VỚI EMAILSTR
    CÁCH THỨ HAI: SỬ DỤNG FIELD + FIELD_VALIDATOR + REGEX TRONG THƯ VIỆN PYDANTIC ĐỂ CÓ THỂ LẤY DỮ LIỆU BẮT BUỘC VỚI VALIDATE DỮ LIỆU
    
    PHẦN 2: SO SÁNH & LỰA CHỌN:
    Tiêu chí                Giải pháp 1:            Giải pháp 2
    
    Độ dễ hiểu              DỄ HIỂU HƠN             KHÓ HIỂU HƠN

 	Số lượng code cần       CODE ÍT                 CODE NHIỀU HƠN
    viết                    HƠN

    Khả năng kiểm           TỐT                     LINH HOẠT HƠN
    soát lỗi

    Độ rõ ràng của cấu      RÕ RÀNG HƠN             RÕ RÀNG HƠN NHƯNG PHẢI ĐỌC VALIDATOR
    trúc dữ liệu

 	TA SẼ SỬ DỤNG GIẢI PHÁP 1:
    VÌ SẼ DỄ HIỂU HƠN SO VỚI NGƯỜI DÙNG VÀ CÓ THỂ CHỈNH SỬA ĐƯỢC DỄ HƠN
    
    CODEEEEEEE
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from pydantic import BaseModel, EmailStr, Field

class EmailAlreadyExistsException(Exception):
    pass
app = FastAPI()

@app.exception_handler(EmailAlreadyExistsException)
async def email_exsist_handler(request: Request, exc:EmailAlreadyExistsException):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Email đã tồn tại trong hệ thống"
        }
    )

class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., gt=0)
    course: str 
    phone: str

students = [
    {
        "email": "existing@gmail.com"
    }
]

def have_email_in_is(students: list[dict[str, str]], email:str) -> bool:
    return any(student["email"] == email for student in students)

@app.post("/students")
def add_student(student:Student):
    if have_email_in_is(students, student.email):
        raise EmailAlreadyExistsException()
    students.append(student.model_dump())
    return {
        "message": "Thêm thành công"
    }
