from pydantic import BaseModel

class Pedido(BaseModel):
    idpedido: int
    idusuario: int
    descripcion: str
from pydantic import BaseModel

class Usuario(BaseModel):
    idusuario: int
    nombre: str
    email: str
