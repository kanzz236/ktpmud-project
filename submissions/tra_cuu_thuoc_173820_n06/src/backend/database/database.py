import os
import re
import unicodedata
from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, with_loader_criteria
from fastapi import Request, HTTPException
import hashlib

# Đường dẫn tuyệt đối theo vị trí file (không phụ thuộc thư mục chạy uvicorn).
# Có thể ghi đè bằng DATABASE_URL hoặc SQLITE_DB_PATH.
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.getenv("SQLITE_DB_PATH") or (BASE_DIR / "sql_app.db"))
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL") or f"sqlite:///{DB_PATH.as_posix()}"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)


def vn_fold(value):
    """Bỏ dấu tiếng Việt và hạ chữ thường, dùng cho tìm kiếm không phân biệt dấu."""
    if value is None:
        return ""
    text = str(value).replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    return text.lower()


@event.listens_for(engine, "connect")
def _register_sqlite_functions(dbapi_connection, _connection_record):
    # SQLite LOWER() chỉ xử lý ASCII; hàm này cho phép tìm "dau dau" ra "đau đầu".
    dbapi_connection.create_function("vn_fold", 1, vn_fold, deterministic=True)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

@event.listens_for(Session, "do_orm_execute")
def _scope_private_rows(state):
    owner = state.session.info.get("owner_id")
    if owner and state.is_select:
        from database.models import Profile, ImageProcessingHistory, SearchHistory
        for model in (Profile, ImageProcessingHistory, SearchHistory):
            state.statement = state.statement.options(with_loader_criteria(model, lambda cls: cls.owner_id == owner, include_aliases=True))

@event.listens_for(Session, "before_flush")
def _assign_private_rows(session, *_):
    from database.models import Profile, ImageProcessingHistory, SearchHistory
    owner = session.info.get("owner_id")
    if owner:
        for row in session.new:
            if isinstance(row, (Profile, ImageProcessingHistory, SearchHistory)):
                row.owner_id = owner
                row.client_ip = session.info.get("client_ip")

def get_db(request: Request):
    token = request.headers.get("X-Client-Token", "")
    if not re.fullmatch(r"[0-9a-f]{64}", token):
        raise HTTPException(401, "Missing or invalid browser session")
    db = SessionLocal(info={"owner_id": hashlib.sha256(token.encode()).hexdigest(), "client_ip": request.client.host if request.client else None})
    try:
        yield db
    finally:
        db.close()
