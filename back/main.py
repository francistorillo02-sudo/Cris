from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, create_all, create_engine, select
from models import Users, Posts

app = FastAPI()

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = create_engine("sqlite:///database.db")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post("/Users/login")
async def login(user_data: Users):
    with Session(engine) as session:
        statement = select(Users).where(
            (Users.username == user_data.username) & 
            (Users.password == user_data.password)
        )
        user = session.exec(statement).first()
        if user:
            return user.id
        return False

@app.post("/Users/signup")
async def signup(user: Users):
    with Session(engine) as session:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user.id

@app.get("/Posts")
async def get_posts():
    with Session(engine) as session:
        return session.exec(select(Posts)).all()