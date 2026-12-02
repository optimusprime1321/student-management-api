from sqlmodel import Field, SQLModel


# table=True - bu model verilənlər bazasında "student" adlı cədvəl kimi yaradılacaq.
class Student(SQLModel, table=True):
    # primary_key=True bu sahənin əsas açar olduğunu bildirir.
    # default=None - id-ni biz göndərmirik, baza onu avtomatik yaradır.
    id: int | None = Field(default=None, primary_key=True)
    first_name: str
    # index=True bu sütun üzrə axtarışı sürətləndirir.
    last_name: str = Field(index=True)
    age: int
    email: str
