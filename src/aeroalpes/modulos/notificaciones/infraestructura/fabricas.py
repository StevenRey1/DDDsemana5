# Propósito: Fábrica para crear repositorios de notificaciones.

from dataclasses import dataclass
from aeroalpes.seedwork.dominio.fabricas import Fabrica
from aeroalpes.seedwork.dominio.repositorios import Repositorio
from aeroalpes.modulos.notificaciones.dominio.repositorios import RepositorioNotificaciones
from aeroalpes.modulos.notificaciones.infraestructura.repositorios import RepositorioNotificacionesSQLAlchemy
from aeroalpes.modulos.notificaciones.infraestructura.excepciones import NoExisteImplementacionParaTipoFabricaExcepcion

@dataclass
class FabricaRepositorio(Fabrica):
    def crear_objeto(self, obj: type, mapeador: any = None) -> Repositorio:
        if obj == RepositorioNotificaciones:
            return RepositorioNotificacionesSQLAlchemy()
        else:
            raise NoExisteImplementacionParaTipoFabricaExcepcion()
