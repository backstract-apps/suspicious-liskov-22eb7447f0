

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f93674585f18464689441561c619d2b5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2MzUzMDAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlMzUxLWVkMDEtNzg0NC1hNGQ2LTE5YmY4MDFlYjhhMCJdfSwicnciOnsibnMiOlsiMDE5ZGUzNTEtZWQwMS03ODQ0LWE0ZDYtMTliZjgwMWViOGEwIl19fSwicmlkIjoiMzgyNDg4MGYtNjlmMi00NzVkLWI0NzUtOGY1NmU1ZjE3ODkwIn0.mieRYSdhjZPG9bYkMS5ljQZ1xZFyYhv3dAiosr6ri9g-ppqY7iW1HGgYZ5aFZNECiGxKUJRGzzCMkLJcoCViDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

