from fastapi import FastAPI

app = FastAPI(title="Estudo de APIs")


@app.get("/ferramentas", summary="Listar ferramentas")
def listar_ferramentas():
    return [
        {"codigo": "LDIN-001", "localizacao": "ESTOQUE"},
        {"codigo": "LDIN-002", "localizacao": "AFIAÇÃO"},
    ]
