import os
import traceback
import jwt
from fastapi import FastAPI, Request, Form, Response, Depends, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Template
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
SECRET_KEY = os.getenv("JWT_SECRET", "default")

app.mount("/static", StaticFiles(directory="static"), name="static")

def get_admin_template():
    with open("templates/admin.html", "r", encoding="utf-8") as f:
        return f.read()

def verify_admin(request: Request):
    token = request.cookies.get('token')
    if not token:
        raise HTTPException(status_code=403, detail="Access denied. Missing JWT.")
    
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        if data.get('role') != 'admin':
            raise HTTPException(status_code=403, detail="Admins only.")
        return data
    except Exception:
        raise HTTPException(status_code=403, detail="Token validation failed.")

@app.get("/")
async def index():
    return Response(content="ERROR 403: Internal Admin API - Unauthorized Access", status_code=403)

@app.get("/dev/healthz")
async def health_check():
    try:
        raise Exception("CRITICAL: Failed to connect to internal Redis cluster.")
    except Exception as e:
        tb = traceback.format_exc()
        return PlainTextResponse(f"Internal Server Error\n\n{tb}", status_code=500)


@app.get("/super-secret-dev-panel", response_class=HTMLResponse)
async def admin_panel_get(request: Request, admin_data: dict = Depends(verify_admin)):
    admin_html = get_admin_template()
    return Template(admin_html).render()

@app.post("/super-secret-dev-panel", response_class=HTMLResponse)
async def admin_panel_post(request: Request, template: str = Form(...), admin_data: dict = Depends(verify_admin)):
    admin_html = get_admin_template()

    try:
        rendered_payload = Template(template).render(request=request, os=os)
        final_html = Template(admin_html).render(template_result=rendered_payload)
        return final_html
    except Exception as e:
        return Template(admin_html).render(template_result=f"Template Error: {str(e)}")