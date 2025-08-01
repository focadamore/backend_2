from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_path = Path("src/static/templates/welcome.html")
    html_content = html_path.read_text(encoding="utf-8")
    return HTMLResponse(content=html_content)
