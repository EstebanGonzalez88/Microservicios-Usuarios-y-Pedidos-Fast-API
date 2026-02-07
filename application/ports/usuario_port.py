from abc import ABC, abstractmethod
from domain.usuario import Usuario

class UsuarioPort(ABC):

    @abstractmethod
    def crear(self, usuario: Usuario):
        pass

    @abstractmethod
    def obtener(self, idusuario: int):
        pass

    @abstractmethod
    def actualizar(self, idusuario: int, nombre: str, email: str):
        pass

    @abstractmethod
    def eliminar(self, idusuario: int):
        pass
