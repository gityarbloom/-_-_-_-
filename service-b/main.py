from play_func import play_svc_b
from fastapi import FastAPI
import uvicorn



app = FastAPI()


@app.post("/get_queue_name_and_play")
def get_queue_name_and_play(queue_name: str):
    play_svc_b(queue_name)