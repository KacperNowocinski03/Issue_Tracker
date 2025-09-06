from fastapi import FastAPI, HTTPException, Body
from sqlmodel import Session, select
from models import Issue
from database import engine, init_db
from typing import List

app = FastAPI()

init_db()

@app.get("/")
def read_root():
	return {"message": "Hello, Issue Tracker!"}

# --- Nowy endpoint: dodawanie zgłoszenia ---
@app.post("/issues")
def create_issue(issue: Issue):
	with Session(engine) as session:
		session.add(issue)
		session.commit()
		session.refresh(issue)
		return issue

# ---Nowy endpoint: wyświetlanie wszytskich zgłoszeń ---
@app.get("/issues", response_model=List[Issue])
def get_issues():
	with Session(engine) as session:
		issues = session.exec(select(Issue)).all()
		return issues

# ---Nowy endpoint: wyświetlanie pojedyńczego zgłoszenia ---
@app.get("/issues/{issue_id}", response_model=Issue)
def get_issue(issue_id: int):
	with Session(engine) as session:
		issue = session.get(Issue, issue_id)
		if not issue:
			raise HTTPException(status_code=404, detail="Issue not found")
		return issue

# ---Nowy endpoint: aktualizacja zgłoszenia ---
@app.put("/issues/{issue_id}", response_model=Issue)
def update_issue(issue_id: int, update_issue: Issue = Body(...)):
	with Session(engine) as session:
		issue = session.get(Issue, issue_id)
		if not issue:
			raise HTTPException(status_code=404, detail="Issue not found")
		issue.title = updated_issue.title
		issue.description = updated_issue.description
		issue.status = updated_issue.status
		session.add(issue)
		session.commit()
		session.refresh(issue)
		return issue

# ---Nowy endpoint: usuwanie zgłoszenia ---
@app.delete("/issues/{issue_id}")
def delete_issue(issue_id: int):
	with Session(engine) as session:
		issue = session.get(Issue, issue_id)
		if not issue:
			raise HTTPException(status_code=404, detail="Issue not found")
		session.delete(issue)
		session.commit()
		return {"detail": f"Issue {issue_id} delted"}

# ---Nowy endpoint: usuwanie wszystkich zgłoszeń ---
@app.delete("/issues")
def delete_all_issues():
	with Session(engine) as session:
		issues = session.exec(select(Issue)).all()
		for issue in issues:
			session.delete(issue)
		session.commit()
		return {"detail": f"Deleted {len(issues)} issues"}
