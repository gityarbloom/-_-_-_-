from fastapi import APIRouter, File, UploadFile
from redis_model import RedisQueueAndCache
import json


router = APIRouter()


@router.get("/")
def say_hello():
    return "HELLO! 👋👋"


@router.post("/send_json")
async def send_json(file: UploadFile = File(...)):
    bin_file = await file.read()
    data_list = json.loads(bin_file.decode("utf-8"))["data_qualities"]["quality"]
    redis = RedisQueueAndCache()
    redis.redis_queue_push("tryning_list", data_list)
    return "Success!"


# @router.post("/send_json_in_body")
# def send_json_in_body(data: dict): #| BaseModel)
#     pass

# @router.post("/send_csv")
# def send_csv(file: UploadFile = File(...)):
# 
#     import pandas as pd
# 
#     df = pd.read_csv(file.file)
#     data = df.to_dict(orient="records")