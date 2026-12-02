from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.exc import ProgrammingError

#TODO: make initalize db function?

class Base(DeclarativeBase):
    pass

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, echo=True)
#HOW LONG IS THISS GOING TO TAKEEEEEEE i thought i dowloaded ts already! why do i type like an npc?

def init_db():
    from core.classes.Bookshelf import Bookshelf
    from core.classes.Book import Book
    from core.classes.Chapters import Chapter
    try:
        Base.metadata.create_all(bind=engine)
    except ProgrammingError as e:
                            print("Caught a SQLAlchemy ProgrammingError!")
                            print("SQL statement:", e.statement)
                            print("Original DB error:", e.orig)