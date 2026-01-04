from pydantic import BaseModel, Field
from typing import Dict, Any, Literal
from datetime import datetime
import uuid


class A2ATask(BaseModel):
    task_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sender: str
    receiver: str
    action: str
    payload: Dict[str, Any]
    created_at: datetime = Field(default_factory=datetime.utcnow)


class A2AResult(BaseModel):
    task_id: str
    status: Literal["accepted", "completed", "failed"]
    output: Dict[str, Any]
    completed_at: datetime = Field(default_factory=datetime.utcnow)