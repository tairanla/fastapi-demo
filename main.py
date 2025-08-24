import time

import uvicorn
from fastapi import FastAPI, Request

from routers import order, user

app = FastAPI()


@app.middleware("http")
async def calc_time_consuming(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    end_time = time.time()
    duration = end_time - start_time
    response.headers["X-Process-Time"] = str(duration)
    return response


@app.middleware("http")
async def log(request: Request, call_next):
    print(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    print(f"Response: {response.status_code}")
    return response


@app.get("/")
def index():
    return {"message": "Hello, World!"}  # pydantic 自动将字典转成 json


@app.get(
    "/str",
    tags=["Demo"],
    summary="这个接口返回一个字符串",
    description="这是一个简单的字符串返回接口",
    deprecated=True,  # 标记为已弃用
)
def get_str():
    return "Hello, World!"


@app.get("/request")
def get_request_info(request: Request):
    url_path = request.url.path
    client_host = request.client.host if request.client else "unknown"
    headers = []
    for header in request.headers.items():
        headers.append({"key": header[0], "value": header[1]})
    return {"url_path": url_path, "client_host": client_host, "headers": headers}


app.include_router(user, prefix="/users", tags=["User"])
app.include_router(order, prefix="/orders", tags=["Order"])


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
