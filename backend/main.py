from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys

# 🧩 Add your module paths
sys.path.append(r"D:\WORK\Python\web\web_app_vsl\backend\auth")
sys.path.append(r"D:\WORK\Python\web\web_app_vsl\backend\modules")

from modules.database import Base, engine
from modules.create_table import User
from auth import routes as auth_routes


# ✅ Test DB connection
try:
    conn = engine.connect()
    print("✅ Database connected successfully!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)


# ✅ Create tables
print("⏳ Creating tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created!")


# 🚀 Initialize FastAPI app
app = FastAPI(title="Sign Language Backend API")


# 🌐 CORS (allow frontend to call API)
origins = [
    "http://localhost:8501",     # Streamlit local
    "http://127.0.0.1:8501",
    "http://localhost:3000",     # optional React dev port
    "http://127.0.0.1:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   # Allow Streamlit app to access
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 🏠 Root route (test API)
@app.get("/")
def root():
    return {"message": "✅ Sign Language Backend is running!"}


# ❤️ Health-check route (useful for monitoring)
@app.get("/health")
def health():
    return {"status": "ok"}


# 🔐 Include auth routes (signup, login)
app.include_router(auth_routes.router)
