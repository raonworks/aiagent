from fastapi import FastAPI
# import uvicorn

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "서비스가 실행중입니다."}

# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
