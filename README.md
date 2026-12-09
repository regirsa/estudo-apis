# Estudo de APIs

Exemplo de uma API REST com Python e FastAPI. A primeira rota lista ferramentas fictícias de usinagem.

## Como a consulta funciona

Quando o cliente envia `GET /ferramentas`, o Uvicorn recebe o pedido. O FastAPI encontra a rota e executa a função `listar_ferramentas`. O cliente recebe o status `200 OK` e a lista em JSON.

| Termo | O que significa neste projeto |
|---|---|
| API | Interface que permite que um programa consulte ou envie dados a outro. |
| Cliente | Quem faz o pedido. Pode ser o navegador, o Postman ou a tela de um sistema. |
| Requisição | O pedido enviado pelo cliente, como `GET /ferramentas`. |
| Método HTTP | O tipo de ação. `GET` consulta dados e `POST` pode ser usado para cadastrar um registro. |
| Rota | O caminho que a API atende, como `/ferramentas`. |
| Resposta | O que o servidor devolve ao cliente, incluindo o status e, neste exemplo, o JSON. |
| Status HTTP | Código que indica o resultado. `200` indica sucesso e `404` indica que o recurso solicitado não foi encontrado. |
| JSON | Formato dos dados trocados. `codigo` e `localizacao` são campos de cada ferramenta. |
| Swagger UI | A tela em `/docs`, onde você pode ver e testar as rotas. |

## Como rodar

Pré-requisito: Python 3 instalado. Abra o terminal na pasta onde está o `main.py`.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

### Linux e macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn main:app --reload
```

Em `main:app`, `main` é o arquivo `main.py` e `app` é a variável criada dentro dele. Para parar o servidor, pressione **Ctrl+C**.

## Como testar

1. Abra o [Swagger UI](http://127.0.0.1:8000/docs) no computador em que a API está rodando.
2. Clique em **GET /ferramentas → Try it out → Execute**.
3. Confira o status `200` e o JSON abaixo.

No Postman, selecione o método **GET**, use `http://127.0.0.1:8000/ferramentas` e clique em **Send**.

```json
[
  {"codigo": "LDIN-001", "localizacao": "ESTOQUE"},
  {"codigo": "LDIN-002", "localizacao": "AFIAÇÃO"}
]
```
## Aula 2 — Buscar uma ferramenta pelo código

A rota `GET /ferramentas/{codigo}` recebe o código da ferramenta pelo endereço.

No Swagger (`/docs`), abra essa rota, clique em **Try it out** e teste:

| Código | Resultado esperado |
|---|---|
| `LDIN-001` | `200 OK` com a ferramenta em `ESTOQUE`. |
| `LDIN-999` | `404 Not Found` com a mensagem `Ferramenta não encontrada`. |

## Exercício

Edite o `main.py` e adicione uma ferramenta `LDIN-003` com localização `ESTOQUE`. Salve e repita a consulta. Confira se o JSON agora tem três ferramentas.

## Próximas aulas

1. Buscar uma ferramenta pelo código e retornar `404` quando ela não existir.
2. Ler a lista de ferramentas de um banco SQLite de treino.
3. Consumir uma API externa para obter coordenadas de um lugar.
