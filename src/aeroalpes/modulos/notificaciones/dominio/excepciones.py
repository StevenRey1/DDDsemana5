# Propósito: Definir las excepciones específicas del dominio de notificaciones.

from aeroalpes.seedwork.dominio.excepciones import ExcepcionDominio

class ExcepcionNotificacion(ExcepcionDominio):
    """Excepción base para el dominio de notificaciones."""
    ...

class EmailInvalido(ExcepcionNotificacion):
    """Se lanza cuando el email del destinatario no es válido."""
    ...

class ContenidoInvalido(ExcepcionNotificacion):
    """Se lanza cuando el contenido de la notificación no es válido."""
    ...

class NotificacionNoEncontrada(ExcepcionNotificacion):
    """Se lanza cuando no se encuentra una notificación."""
    ...
