from application.ports.usuario_port import UsuarioPort
from domain.usuario import Usuario

class UsuarioAdapter(UsuarioPort):

    def __init__(self):
        self.usuarios = []

    def crear(self, usuario: Usuario):
        self.usuarios.append(usuario)
        return usuario

    def obtener(self, idusuario: int):
        return next((u for u in self.usuarios if u.idusuario == idusuario), None)

    def actualizar(self, idusuario: int, nombre: str, email: str):
        usuario = self.obtener(idusuario)
        if usuario:
            usuario.nombre = nombre
            usuario.email = email
        return usuario

    def eliminar(self, idusuario: int):
        usuario = self.obtener(idusuario)
        if usuario:
            self.usuarios.remove(usuario)
            return True
        return False
