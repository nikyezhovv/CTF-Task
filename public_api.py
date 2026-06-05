from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from lxml import etree

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def index_get():
    with open("templates/public.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/")
async def index_post(request: Request):
    xml_data = await request.body()
    if not xml_data:
        return PlainTextResponse("Error: No XML data")
    
    try:
        parser = etree.XMLParser(resolve_entities=True, no_network=False)
        root = etree.fromstring(xml_data, parser)
        name_node = root.find('name')
        if name_node is not None and name_node.text:
            return PlainTextResponse(f"Success! Invoice registered for:\n{name_node.text}")
        return PlainTextResponse("Error: XML must contain a <name> tag.")
    except Exception:
        return PlainTextResponse("Fatal Error: XML Parsing failed.")