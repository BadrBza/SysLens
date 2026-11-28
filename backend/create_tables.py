from app.database.connection import Base, engine
from app.database.models import Document

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")