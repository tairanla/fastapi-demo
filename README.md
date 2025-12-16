# FastAPI

## Get Started

Initialize a new FastAPI project:

```bash
uv init fastapi-demo && cd fastapi-demo

uv add fastapi
uv tool install uvicorn
```

Write your FastAPI application code in `main.py`:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"message": "Hello, World!"}
```

Run the application with:

```bash
uv run main.py

# 或者使用 uvicorn 运行
uv run uvicorn main:app --reload
```

Get response:

```bash
$ curl http://localhost:8000/
{"message":"Hello, World!"}
```

使用 fastapi 命令运行程序：~~~~

```bash
uv add "fastapi[standard]"

fastapi dev # 自动热重载，调试友好，相当于 uvicorn --reload
# 或
fastapi run
# 或
fastapi dev ./main.py
# 或
fastapi run ./main.py
```

Get FastAPI docs from <http://localhost:8000/docs>

## FastAPI 路径装饰器

- @app.get()
- @app.post()
- @app.put()
- @app.delete()
- @app.patch()
- @app.options()
- @app.head()
- @app.trace()
