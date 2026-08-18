import uvicorn
from .main import app

def main() -> None:
    print("Hello from aiagent!")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
