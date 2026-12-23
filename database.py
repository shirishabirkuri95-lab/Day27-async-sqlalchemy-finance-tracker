import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base
with open("config.json") as f: config=json.load(f)
engine = create_engine(config["database_url"])
Session = sessionmaker(bind=engine)
def init_db():
    Base.metadata.create_all(engine)
    print("Database tables created")
