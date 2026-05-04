from fastapi.staticfiles import StaticFiles
from fasstapi import FastAPI 
import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types


app = FastAPI()


app.mount("/", StaticFiles(directory="static", html=True), name="static")