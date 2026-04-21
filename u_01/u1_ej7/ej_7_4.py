from fastapi import FastAPI, status

app = FastAPI()


@app.post("/items/", status_code=status.HTTP_202_ACCEPTED)
async def create_item(name: str = "default name"):
    return {"name": name}
