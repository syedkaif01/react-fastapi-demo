from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to connect without CORS issues
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/user")
def get_user():
    return {
        "name": "Syed Kaif Ali",
        "email": "kaif@example.com",
        "role": "Software Engineer",
        "location": "Delhi, India"
    }
