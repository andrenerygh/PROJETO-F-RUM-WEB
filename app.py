from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Configuração de arquivos estáticos e templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Banco de dados em memória
posts = [
    {
        "id": 1,
        "titulo": "Meu primeiro post",
        "resumo": "Resumo...",
        "conteudo": "Conteúdo completo...",
        "autor": "Carlos"
    }
]
proximo_id = 2

# --- Rotas (Controller) ---

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"posts": posts}
    )

@app.get("/post/{id}", response_class=HTMLResponse)
async def view_post(request: Request, id: int):
    post = next((p for p in posts if p["id"] == id), None)
    return templates.TemplateResponse(
        request=request, name="post.html", context={"post": post}
    )

@app.get("/create", response_class=HTMLResponse)
async def create_form(request: Request):
    return templates.TemplateResponse(
        request=request, name="create.html", context={}
    )

@app.post("/create")
async def create_post(
    titulo: str = Form(...),
    resumo: str = Form(...),
    conteudo: str = Form(...),
    autor: str = Form(...)
):
    global proximo_id
    novo_post = {
        "id": proximo_id,
        "titulo": titulo,
        "resumo": resumo,
        "conteudo": conteudo,
        "autor": autor
    }
    posts.append(novo_post)
    proximo_id += 1
    return RedirectResponse(url="/", status_code=303)

@app.get("/edit/{id}", response_class=HTMLResponse)
async def edit_form(request: Request, id: int):
    post = next((p for p in posts if p["id"] == id), None)
    return templates.TemplateResponse(
        request=request, name="edit.html", context={"post": post}
    )

@app.post("/edit/{id}")
async def edit_post(
    id: int,
    titulo: str = Form(...),
    resumo: str = Form(...),
    conteudo: str = Form(...),
    autor: str = Form(...)
):
    post = next((p for p in posts if p["id"] == id), None)
    if post:
        post["titulo"] = titulo
        post["resumo"] = resumo
        post["conteudo"] = conteudo
        post["autor"] = autor
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{id}")
async def delete_post(id: int):
    global posts
    posts = [p for p in posts if p["id"] != id]
    return RedirectResponse(url="/", status_code=303)
