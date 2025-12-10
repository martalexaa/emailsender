from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_mail import FastMail, MessageSchema, MessageType
from starlette.responses import JSONResponse

from config import conf
from schemas import EmailSchema

app = FastAPI()

# origins = os.getenv("CORS_ALLOW_ORIGINS", "*").split(",")
origins = [
  "http://localhost:3002",
  "http://localhost:3001",
  "http://localhost:3000",
  "http://localhost:3003"
  "https://sandboxapp.plan-y.com",
  "https://app.plan-y.com",
  "https://sandboxuser.plan-y.com"
  ]

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


html = """
<p>Thanks for using FastAPI-Mail</p>
"""

@app.get("/")
def index():
    return {"status": "mail server is running"}

@app.post("/email")
async def simple_send(email: EmailSchema):
    message = MessageSchema(
        subject="FastAPI-Mail Test",
        recipients=email.email,
        body=html,
        subtype=MessageType.html,
    )

    fm = FastMail(conf)
    await fm.send_message(message)

    return JSONResponse(
        status_code=200,
        content={"message": "Email has been sent"}
    )