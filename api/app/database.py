from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://hydro:hydro@db:5432/hydro"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)