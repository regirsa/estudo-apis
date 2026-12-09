from fastapi import FastAPI, HTTPException

app = FastAPI(title="Estudo de APIs")

FERRAMENTAS = [
    {"codigo": "LDIN-001", "localizacao": "ESTOQUE"},
    {"codigo": "LDIN-002", "localizacao": "AFIAÇÃO"},
]


@app.get("/ferramentas", summary="Listar ferramentas")
def listar_ferramentas():
    return FERRAMENTAS


@app.get("/ferramentas/{codigo}", summary="Buscar ferramenta pelo código")
def buscar_ferramenta(codigo: str):
    for ferramenta in FERRAMENTAS:
        if ferramenta["codigo"] == codigo:
            return ferramenta

    raise HTTPException(status_code=404, detail="Ferramenta não encontrada")
