import os
from sqlmodel import create_engine, Session

sqlite_url = os.getenv("SQLITE_URL", "sqlite:///./ios-rss-feed.db")

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def get_session():
    with Session(engine) as session:
        yield session