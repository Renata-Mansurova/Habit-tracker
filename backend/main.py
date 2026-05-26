from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import engine, Base, get_db
from backend import crud
from backend.schemas import HabitCreate, HabitResponse, HabitUpdate

from backend.models import Habits

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Habit Tracker API"}


@app.post("/habits", response_model=HabitResponse)
def create_habit(habit: HabitCreate, db: Session = Depends(get_db)):
    return crud.create_habit(db, habit)

@app.get("/habits", response_model=list[HabitResponse])
def get_all_habits(db: Session = Depends(get_db)):
    return crud.get_habits(db)

@app.get("/habits/{habit_id}", response_model=HabitResponse)
def get_habit(habit_id: int, db: Session=Depends(get_db)):
    habit = crud.get_by_id(db, habit_id)

    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    
    return habit

@app.put("/habits/{habit_id}", response_model=HabitResponse)
def update_habit(habit_id: int, habit: HabitUpdate, db: Session = Depends(get_db)):
    updated = crud.update_habit(db, habit_id, habit)

    if not updated:
        raise HTTPException(status_code=404, detail="Habit not found")
    
    return updated

@app.delete("/habits/{habit_id}")
def delete_habit(habit_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_habit(db, habit_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Habit not found")
    
    return {'message': 'Habit deleted successfully'}