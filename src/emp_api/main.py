from fastapi import FastAPI
from pydantic import BaseModel

from emp_api.database import SessionLocal
from emp_api.models import Employee


app = FastAPI()


class EmployeeCreate(BaseModel):
    name: str
    email: str


@app.get("/")
def home():
    return {
        "message": "Employee API Running"
    }


@app.post("/employees")
def create_employee(employee: EmployeeCreate):

    db = SessionLocal()

    db_employee = Employee(
        name=employee.name,
        email=employee.email
    )

    db.add(db_employee)

    db.commit()

    db.close()

    return {
        "message": "Employee created successfully"
    }
