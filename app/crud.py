# app/crud.py

from sqlalchemy.orm import Session
from .models import Note
from .schemas import NoteCreate, NoteUpdate

# Создать заметку
def create_note(db: Session, note: NoteCreate):
    db_note = Note(title=note.title, content=note.content)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

# Получить все заметки
def get_notes(db: Session):
    return db.query(Note).all()

# Получить одну заметку по ID
def get_note(db: Session, note_id: int):
    return db.query(Note).filter(Note.id == note_id).first()

# Обновить заметку
def update_note(db: Session, note_id: int, note_data: NoteUpdate):
    note = get_note(db, note_id)
    if note:
        note.title = note_data.title
        note.content = note_data.content
        db.commit()
        db.refresh(note)
    return note

# Удалить заметку
def delete_note(db: Session, note_id: int):
    note = get_note(db, note_id)
    if note:
        db.delete(note)
        db.commit()
    return note
