from sqlmodel import SQLModel, create_engine

# SQLite bazası layihə qovluğunda students.db faylı kimi yaradılacaq.
DATABASE_URL = "sqlite:///students.db"

# Engine - Python kodu ilə verilənlər bazası arasında əlaqəni quran obyektdir.
# echo=True icra olunan SQL sorğularını terminalda göstərir (öyrənmək üçün faydalıdır).
# check_same_thread=False SQLite-ın FastAPI ilə fərqli thread-lərdə işləməsinə icazə verir.
engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False},
)


def create_db_and_tables():
    # table=True olan bütün modellər üçün cədvəllər yaradılır.
    # Cədvəl artıq varsa, yenidən yaradılmır.
    SQLModel.metadata.create_all(engine)
