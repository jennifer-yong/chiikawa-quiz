import io
from fastapi import FastAPI, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from quiz import make_quiz

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/quiz")
def quiz(pdf: UploadFile):
    return {"quiz": make_quiz(io.BytesIO(pdf.file.read()))}