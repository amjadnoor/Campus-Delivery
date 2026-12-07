import json
from fastapi import APIRouter, Request
from pathlib import Path
from dependencies import templates

router = APIRouter(tags=["Pages"])

BASE_DIR = Path(__file__).resolve().parent.parent
JSON_FILE = BASE_DIR / "data/data.json"


@router.get('/')
async def landing_page(request: Request):
    with open(JSON_FILE, "r", encoding="utf-8") as file:
        dummy_data = json.load(file)
    return templates.TemplateResponse(request=request, name='index.html', context={"data": dummy_data})
