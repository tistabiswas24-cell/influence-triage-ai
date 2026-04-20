from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional

class Category(str, Enum):
    SPAM = "spam"
    NORMAL = "normal"
    URGENT = "urgent"

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class ActionType(str, Enum):
    IGNORE = "ignore"
    REPLY = "reply"
    ESCALATE = "escalate"

class Observation(BaseModel):
    email: str

class Action(BaseModel):
    category: Category
    priority: Priority
    action: ActionType

class Reward(BaseModel):
    score: float