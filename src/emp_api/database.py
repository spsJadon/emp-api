from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from emp_api.models import Base


DATABASE_URL = (
    "postgresql+psycopg://postgres:root@localhost:5432/employee_db"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine
)

Base.metadata.create_all(bind=engine)