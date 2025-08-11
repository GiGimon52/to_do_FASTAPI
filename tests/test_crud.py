import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app import models, crud
from app.database import Base
from app.schemas import NoteCreate, NoteUpdate

# Создаём in-memory SQLite базу
SQLALCHEMY_TEST_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Фикстура создаёт таблицы перед каждым тестом
@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=engine)  # создать таблицы
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)  # удалить таблицы после


def test_create_and_get_note(db_session):
    note_data = NoteCreate(title="Тест", content="Контент")
    new_note = crud.create_note(db_session, note_data)

    assert new_note.id is not None
    assert new_note.title == "Тест"
    assert new_note.content == "Контент"

    fetched = crud.get_note(db_session, new_note.id)
    assert fetched.title == "Тест"


def test_update_note(db_session):
    note_data = NoteCreate(title="Старое", content="Старый контент")
    note = crud.create_note(db_session, note_data)

    updated = crud.update_note(db_session, note.id, NoteUpdate(title="Новое", content="Новый контент"))

    assert updated.title == "Новое"
    assert updated.content == "Новый контент"


def test_delete_note(db_session):
    note_data = NoteCreate(title="Удалить", content="Удалить контент")
    note = crud.create_note(db_session, note_data)

    crud.delete_note(db_session, note.id)
    assert crud.get_note(db_session, note.id) is None
