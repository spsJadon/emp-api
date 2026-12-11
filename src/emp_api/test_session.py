from database import SessionLocal

db = SessionLocal()

print(type(db))

db.close()