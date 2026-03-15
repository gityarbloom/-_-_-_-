from play_func import play_svc_b
from fastapi import FastAPI
import uvicorn



app = FastAPI()


@app.post("/get_queue_name_and_play")
def get_queue_name_and_play(queue_name: str):
    play_svc_b(queue_name)



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8210)