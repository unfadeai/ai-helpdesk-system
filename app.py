from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status":"AI Helpdesk running"}

@app.post("/chat")
def chat(query: Query):

    msg=query.message.lower()

    if "refund" in msg:
        reply="Your refund is processing and will be completed soon."

    elif "order" in msg:
        reply="Your order is currently in transit."

    elif "account" in msg:
        reply="Please check your email to verify your account."

    else:
        reply="Our support team will contact you."

    return {"reply":reply}
