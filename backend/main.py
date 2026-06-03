from fastapi import FastAPI
from pydantic import BaseModel
from backend.database import init_db, save_registration
import sqlite3

app = FastAPI()

# Create database and table when app starts
init_db()


# Registration Model
class Registration(BaseModel):
    name: str
    email: str
    phone: str
    webinar: str
    webinar_date: str
    webinar_time: str
    platform: str


# Home Route
@app.get("/")
def home():
    return {
        "project": "VoxaMeet AI",
        "status": "running"
    }


# Register User
@app.post("/register")
def register(data: Registration):

    save_registration(
    data.name,
    data.email,
    data.phone,
    data.webinar,
    data.webinar_date,
    data.webinar_time,
    data.platform
)
    return {
        "message": "Registration saved successfully",
        "user": {
            "name": data.name,
            "email": data.email,
            "webinar": data.webinar,
            "platform": data.platform
        }
    }


# View All Registrations
@app.get("/registrations")
def get_registrations():

    conn = sqlite3.connect("database/voxa_meet.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM registrations
    """)

    registrations = cursor.fetchall()

    conn.close()

    return {
        "registrations": registrations
    }