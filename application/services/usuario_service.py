from domain.usuario import Usuario
from application.ports.usuario_port import UsuarioPort

class UsuarioService:

    def __init__(self, repo: UsuarioPort):
        self.repo = repo

    def crear_usuario(self, usuario: Usuario):
        return self.repo.crear(usuario)

    def obtener_usuario(self, idusuario: int):
        return self.repo.obtener(idusuario)

    def actualizar_usuario(self, idusuario: int, nombre: str, email: str):
        return self.repo.actualizar(idusuario, nombre, email)

    def eliminar_usuario(self, idusuario: int):
        return self.repo.eliminar(idusuario)
