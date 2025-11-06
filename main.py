from fastapi import FastAPI

from api.v1.user.routers import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def main():
    print("Hello from posso-faltar!")
    return {"msg": "Posso faltar"}


# Cadastro das disciplinas e carga horaria
print("Sua mae")
