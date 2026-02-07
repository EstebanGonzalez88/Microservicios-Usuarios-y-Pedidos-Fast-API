from fastapi import FastAPI, HTTPException
from domain.usuario import Usuario
from infraestructura.adapters.usuario_adapter import UsuarioAdapter
from application.services.usuario_service import UsuarioService

app = FastAPI(title="Microservicio Usuarios")

repo = UsuarioAdapter()
service = UsuarioService(repo)

@app.post("/usuarios")
def crear_usuario(usuario: Usuario):
    return service.crear_usuario(usuario)

@app.get("/usuarios/{idusuario}")
def obtener_usuario(idusuario: int):
    usuario = service.obtener_usuario(idusuario)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@app.put("/usuarios/{idusuario}")
def actualizar_usuario(idusuario: int, nombre: str, email: str):
    usuario = service.actualizar_usuario(idusuario, nombre, email)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@app.delete("/usuarios/{idusuario}")
def eliminar_usuario(idusuario: int):
    if not service.eliminar_usuario(idusuario):
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"mensaje": "Usuario eliminado"}
