from fastapi import APIRouter, File, UploadFile
import json


router = APIRouter()


@router.get("/say_hello")
def say_hello():
    return "HELLO! 👋👋"


@router.post("/send_json")
async def send_json(file: UploadFile = File(...)):
    str_file = await file.read()
    data = json.loads(str_file.decode("utf-8"))
    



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