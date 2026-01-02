from typing import List, Optional
from pydantic import BaseModel

class SetEntry(BaseModel):
    reps: int
    weight: float

class ExerciseEntry(BaseModel):
    name: str
    sets: List[SetEntry]

class WorkoutCreate(BaseModel):
    date: str
    type: str
    notes: Optional[str] = None
    exercises: List[ExerciseEntry]

class WorkoutUpdate(BaseModel):
    notes: Optional[str] = None
    type: Optional[str] = None
