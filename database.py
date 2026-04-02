

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-573f0456a1154bc2a8f3a58a22fb8d30-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMzI3NTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZTI4LTMzMDEtNzlkOC1hODk0LTI1ODVlOTlmYjQyOCJdfSwicnciOnsibnMiOlsiMDE5ZDRlMjgtMzMwMS03OWQ4LWE4OTQtMjU4NWU5OWZiNDI4Il19fSwicmlkIjoiODdkOGFkMTAtZTA0Yy00Y2QxLThlMzktNjViMmNmOTQ0OWRmIn0.RBMSEfs0sm0mTK6-1MnYBlKRg5ZBle0KBPQkRu-6-DmPXcXmUNDUqdu9iXznP8FSz-55CXA9YYY_GeKcJNCaCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

