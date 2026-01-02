from fastapi import APIRouter, HTTPException, status
from .models import WorkoutCreate, WorkoutUpdate

router = APIRouter(prefix="/workouts", tags=["workouts"])

workouts_db = []
next_id = 1

@router.post("", status_code=status.HTTP_201_CREATED)
def create_workout(workout: WorkoutCreate):
    global next_id
    new_workout = workout.model_dump()
    new_workout["id"] = next_id
    next_id += 1
    workouts_db.append(new_workout)
    return new_workout

@router.get("")
def list_workouts():
    return workouts_db

@router.get("/{workout_id}")
def get_workout(workout_id: int):
    for w in workouts_db:
        if w["id"] == workout_id:
            return w
    raise HTTPException(status_code=404, detail="Workout not found")

@router.patch("/{workout_id}")
def update_workout(workout_id: int, updates: WorkoutUpdate):
    for w in workouts_db:
        if w["id"] == workout_id:
            if updates.notes is not None:
                w["notes"] = updates.notes
            if updates.type is not None:
                w["type"] = updates.type
            return w
        raise HTTPException(status_code=404, detail="Workout not found")

@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workout(workout_id: int):
    for index, w in enumerate(workouts_db):
        if w ["id"] == workout_id:
            workouts_db.pop(index)
            return
        raise HTTPException(status_code=404, detail="Workout not found")


