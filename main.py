from fastapi import FastAPI, status
from fastapi.staticfiles import StaticFiles
from routers import pages

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get('/health', status_code=status.HTTP_200_OK)
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}


app.include_router(pages.router)
