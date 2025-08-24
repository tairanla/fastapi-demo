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
