from enum import Enum


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


status = Status.PENDING

print(status)
# Status.PENDING

print(status.name)
# PENDING

print(status.value)
# pending

status = Status.PENDING

if status == Status.PENDING:
    print("Vazifa kutilmoqda")


for status in Status:
    print(status.name, status.value)


from enum import Enum
from pydantic import BaseModel


class Status(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class TodoCreate(BaseModel):
    title: str
    status: Status = Status.PENDING
