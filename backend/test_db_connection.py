
from database import engine, Base
from models import ConsentRecord

Base.metadata.create_all(bind=engine)

print("SUCCESS: Database tables created!")
print("Table: consent_records")
