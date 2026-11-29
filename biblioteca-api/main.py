from fastapi import FastAPI

app = FastAPI(title="Biblioteca API", version="0.1.0")


@app.get("/")
def raiz():
    return {"mensagem": "teste de api, tudo certo!"}


@app.get("/health")
def health():
    return {"status": "rodando", "mensagem": "API está saudável!"}