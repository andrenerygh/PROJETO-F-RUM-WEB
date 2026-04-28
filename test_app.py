import sys
import os
sys.path.append('/home/ubuntu/project')

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

try:
    # Teste Home
    response = client.get("/")
    print(f"Home Status: {response.status_code}")
    
    # Teste Criar
    response = client.post("/create", data={
        "titulo": "Post Teste",
        "resumo": "Resumo Teste",
        "autor": "Autor Teste",
        "conteudo": "Conteudo Teste"
    }, follow_redirects=False)
    print(f"Create Status: {response.status_code}")
    
    # Teste Ver Post 2
    response = client.get("/post/2")
    print(f"View Post 2 Status: {response.status_code}")
    
    # Teste Editar
    response = client.post("/edit/2", data={
        "titulo": "Post Editado",
        "resumo": "Resumo Editado",
        "autor": "Autor Editado",
        "conteudo": "Conteudo Editado"
    }, follow_redirects=False)
    print(f"Edit Status: {response.status_code}")
    
    # Teste Deletar
    response = client.post("/delete/2", follow_redirects=False)
    print(f"Delete Status: {response.status_code}")
    
except Exception as e:
    print(f"Exceção: {e}")
