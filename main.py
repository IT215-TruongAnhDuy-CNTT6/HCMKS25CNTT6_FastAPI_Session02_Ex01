from fastapi import FastAPI

app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_all_students():
    return {
        "message": "Danh sach sinh vien: ",
        "data": students
    }