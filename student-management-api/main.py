from fastapi import FastAPI

from database import create_db_and_tables
from routers import students

app = FastAPI(title="Student Management API")

# Modellər import olunduqdan sonra cədvəllər yaradılır.
create_db_and_tables()

# include_router - router-də yazılmış endpoint-ləri tətbiqə qoşur.
app.include_router(students.router)
