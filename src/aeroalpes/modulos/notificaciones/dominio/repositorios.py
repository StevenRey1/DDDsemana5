# Propósito: Definir las interfaces de repositorio que seguirán las implementaciones 
# de infraestructura para persistir notificaciones.

from abc import ABC, abstractmethod
from aeroalpes.modulos.notificaciones.dominio.entidades import Notificacion
from aeroalpes.seedwork.dominio.repositorios import Repositorio

class RepositorioNotificaciones(Repositorio, ABC):
    
    @abstractmethod
    def obtener_por_id(self, id: str) -> Notificacion:
        ...

    @abstractmethod
    def agregar(self, notificacion: Notificacion):
        ...

    @abstractmethod
    def actualizar(self, notificacion: Notificacion):
        ...

    @abstractmethod
    def eliminar(self, id: str):
        ...
