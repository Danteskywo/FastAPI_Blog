from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgres:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"chek_same_thread":False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

