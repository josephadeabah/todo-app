from fastapi import FastAPI, Request, Form, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
import models
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def read_root(request: Request, db: Session = Depends(get_db)):
    todos = db.query(models.Todo).all()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"todos": todos}
    )

@app.post("/add")
def add_todo(task: str = Form(...), db: Session = Depends(get_db)):
    new_todo = models.Todo(task=task)
    db.add(new_todo)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/delete/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo:
        db.delete(todo)
        db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/complete/{todo_id}")
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo:
        todo.completed = True
        db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/edit/{todo_id}", response_class=HTMLResponse)
def edit_todo_page(todo_id: int, request: Request, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    return templates.TemplateResponse(
        request,
        "edit.html",
        {"todo": todo}
    )

@app.post("/edit/{todo_id}")
def edit_todo(todo_id: int, task: str = Form(...), db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo:
        todo.task = task
        db.commit()
    return RedirectResponse(url="/", status_code=303)