

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fee016de9b1c4cadb94bc8ba1b915f7d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg1Njc3MDMsInAiOnsicm9hIjp7Im5zIjpbImFkODdkOWRhLTg3YTAtNDgwZC1hYmMyLTFjNTllYjUwY2EzZiJdfSwicnciOnsibnMiOlsiYWQ4N2Q5ZGEtODdhMC00ODBkLWFiYzItMWM1OWViNTBjYTNmIl19fSwicmlkIjoiYmJhYjFjYzEtNTNmMS00ZGE4LWE5MjctZGVhZmY5MWU2MjQ2In0.-3d901pP_l9_PvGNlMP09Pp5ipuQIuWG3B6subIAmgNUEUto5wEfcTkndxtQVfn0DLrBGAYZ983RBwJlDpveBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

