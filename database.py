from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
# TẠO MỘT URL ĐỂ CẤU HÌNH KẾT NỐI VỚI DATABASE 
# mysql+pymysql://<user_name>:<password>@<host>:<port>/<db_name>

SQLALCHEMY_DATABASE = "mysql+pymysql://root:12345678@127.0.0.1:3306/Demon"

engine = create_engine(SQLALCHEMY_DATABASE)

SessionLocal = sessionmaker(autoflush = False, autocommit = False , bind= engine)
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()