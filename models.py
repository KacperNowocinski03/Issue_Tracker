from sqlmodel import SQLModel, Field

class Issue(SQLModel, table=True):
	id: int | None = Field(default=None, primary_key=True)
	title: str
	description: str
	status: str = "open"
