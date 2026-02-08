import jinja2
import uvicorn
import telebot
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

BOT_TOKEN = "8486676118:AAGdfETRxTXma8sNMQex5LrgHLAMtMxyAcI"
bot = telebot.TeleBot(BOT_TOKEN)

@app.get("/", response_class=HTMLResponse)
def page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/feedback")
def send(name: str = Form(...), mail: str = Form(...), number: str = Form(...), text: str = Form(...)):
    bot.send_message("-1003856109957", f"Name: {name}\nMail: {mail}\nTelephone: {number}\nProblem: {text}\n")
    return {"success": True, "message": "Thank You! Wait until we get back online.."}

uvicorn.run(app, host="127.0.0.1", port=8000)