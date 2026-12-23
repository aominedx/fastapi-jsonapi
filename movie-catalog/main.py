import uvicorn

from core.config import settings
from create_app import create_app

app = create_app()

if __name__ == "__main__":
    uvicorn.run("main:app", host=settings.run.host, port=settings.run.port, reload=True)
