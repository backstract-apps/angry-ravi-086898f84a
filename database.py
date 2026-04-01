

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ce7c6240e0b44978ba1874bbe01aa9cd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMjM0NjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0N2E0LTg5MDEtNzU3YS04ZDhiLTE0NDRkOGEwZjdiMyJdfSwicnciOnsibnMiOlsiMDE5ZDQ3YTQtODkwMS03NTdhLThkOGItMTQ0NGQ4YTBmN2IzIl19fSwicmlkIjoiYjk3ZDkwYTQtNzlmZS00OGY5LTkxNjUtYTM2ZjM4MjIyZDA3In0.rQPjTHmrPVm4UDAeFaPvUUlXi6ryfmymVWKl3dnrj1i4igptrV_P00jJflkJEPQ2puOXovICDnBGxf7SCJeVBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

