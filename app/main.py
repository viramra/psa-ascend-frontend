# app/main.py

from fastapi import FastAPI
from . import models
from .database import engine
from .routers import onboarding, fairpath, career, wellbeing

# This line creates all the tables in your SQLite database
# defined in models.py the first time you run it.
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PSA Ascend API",
    description="Backend for the PSA Code Sprint 2024 AI Career Co-pilot",
    version="0.1.0"
)

# Include all the modular routers
app.include_router(onboarding.router)
app.include_router(fairpath.router)
app.include_router(career.router)
app.include_router(wellbeing.router)

# A simple root endpoint to check if the server is running
@app.get("/")
def read_root():
    return {"message": "Welcome to the PSA Ascend API!"}

# We should also add a simple User creation endpoint here
# This is a HACKATHON SHORTCUT. In production, this would be a full auth system.
from . import schemas, models
from .database import SessionLocal, get_db
from fastapi import Depends

@app.post("/users", response_model=schemas.User, tags=["Users (Setup)"])
def create_user(user: schemas.UserCreate, db: SessionLocal = Depends(get_db)):
    # In a real app: hash the password!
    # from passlib.context import CryptContext
    # pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    # hashed_password = pwd_context.hash(user.password)
    hashed_password = user.password + "_hashed" # HACKATHON
    
    db_user = models.User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        role=user.role,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user