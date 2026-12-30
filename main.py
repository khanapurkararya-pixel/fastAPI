from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "FastAPI is working!"}

    from fastapi import FastAPI

app = FastAPI()

@app.get("/add")
def add_numbers(a: float, b: float):
    return {
        "a": a,
        "b": b,
        "sum": a + b
    }