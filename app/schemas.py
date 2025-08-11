from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from pydantic import ConfigDict


class NoteBase(BaseModel):
    title: str
    content: str

class NoteCreate(NoteBase):
    pass

class NoteUpdate(NoteBase):  # или с Optional, если хочешь частичное обновление
    pass

class NoteRead(NoteBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)