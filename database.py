from sqlmodel import create_engine, SQLModel

sqlite_url = "sqlite:///database.db"
engine = create_engine(sqlite_url, echo=True)

def init_db():
	SQLModel.metadata.create_all(engine)
