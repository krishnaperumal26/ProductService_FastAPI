from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import database_model

db_url = 'postgresql://postgres:root@localhost:5433/product_fast'
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def create_db_and_tables():
    database_model.Base.metadata.create_all(bind=engine)