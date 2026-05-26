from sqlalchemy.orm import Session

from backend.models import Habits
from backend.schemas import HabitCreate, HabitUpdate

def create_habit(db: Session, habit: HabitCreate):
    db_habit = Habits(**habit.model_dump())
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit

def get_all(db: Session):
    return db.query(Habits).all()

def get_by_id(db: Session, habit_id: int):
    return db.query(Habits).filter(Habits.id == habit_id).first()

def update_habit(db: Session, habit_id: int, habit: HabitUpdate):
    db_habit = db.query(Habits).filter(Habits.id == habit_id).first()

    if not db_habit:
        return None
    
    update_habit = habit.model_dump(exclude_unset=True)
    for key, value in update_habit.items():
        setattr(db_habit, key, value)

    db.commit()
    db.refresh(db_habit)

    return db_habit

def delete_habit(db: Session, habit_id: int):
    db_habit = db.query(Habits).filter(Habits.id == habit_id).first()

    if not db_habit:
        return None
    
    db.delete(db_habit)
    db.commit()

    return {'message': 'Habit is successfully deleted'}