# Propósito: Manejar los eventos de dominio de notificaciones y eventos de pagos para
# crear y procesar notificaciones automáticamente.

import logging
from aeroalpes.seedwork.aplicacion.handlers import Handler
from aeroalpes.modulos.notificaciones.infraestructura.despachadores import Despachador
from aeroalpes.modulos.notificaciones.dominio.entidades import Notificacion
from aeroalpes.modulos.notificaciones.infraestructura.servicio_email import ServicioEmail
import aeroalpes.modulos.notificaciones.dominio.objetos_valor as ov

class HandlerNotificacionIntegracion(Handler):

    @staticmethod
    def handle_notificacion_creada(evento):
        print('===================================================================')
        print(f'¡HANDLER: Evento NotificacionCreada recibido! ID: {evento.notificacion_id}')
        print('===================================================================')
        despachador = Despachador()
        despachador.publicar_evento(evento, 'eventos-notificacion')

    @staticmethod
    def handle_notificacion_enviada(evento):
        print('===================================================================')
        print(f'¡HANDLER: Evento NotificacionEnviada recibido! ID: {evento.notificacion_id}')
        print('===================================================================')
        despachador = Despachador()
        despachador.publicar_evento(evento, 'eventos-notificacion')

    @staticmethod
    def handle_notificacion_fallida(evento):
        print('===================================================================')
        print(f'¡HANDLER: Evento NotificacionFallida recibido! ID: {evento.notificacion_id}')
        print('===================================================================')
        despachador = Despachador()
        despachador.publicar_evento(evento, 'eventos-notificacion')

class HandlerEventosPago(Handler):
    """Handler que escucha eventos de pagos y crea notificaciones automáticamente."""

    @staticmethod
    def handle_pago_creado(evento):
        print('===================================================================')
        print(f'¡NOTIFICACIONES: Pago creado detectado! ID: {evento.pago_id}')
        print('===================================================================')
        
        # Crear notificación para pago creado
        notificacion = Notificacion()
        notificacion.destinatario_email = ov.DestinatarioEmail("socio@aeroalpes.com")
        notificacion.tipo_notificacion = ov.TipoNotificacion.PAGO_CREADO
        notificacion.contenido = ov.ContenidoNotificacion(
            asunto="Nuevo pago creado",
            cuerpo=f"Se ha creado un nuevo pago con ID: {evento.pago_id} por un monto de {evento.monto_total} {evento.moneda}"
        )
        notificacion.id_pago = ov.IdPago(evento.pago_id)
        
        # Crear la notificación (dispara evento NotificacionCreada)
        notificacion.crear_notificacion(notificacion)
        
        # Simular envío de email
        servicio_email = ServicioEmail()
        try:
            servicio_email.enviar_email(
                destinatario=notificacion.destinatario_email.valor,
                asunto=notificacion.contenido.asunto,
                cuerpo=notificacion.contenido.cuerpo
            )
            notificacion.marcar_como_enviada()
        except Exception as e:
            notificacion.marcar_como_fallida(str(e))

    @staticmethod
    def handle_pago_procesado(evento):
        print('===================================================================')
        print(f'¡NOTIFICACIONES: Pago procesado detectado! ID: {evento.pago_id}')
        print('===================================================================')
        
        # Crear notificación para pago procesado
        notificacion = Notificacion()
        notificacion.destinatario_email = ov.DestinatarioEmail("socio@aeroalpes.com")
        notificacion.tipo_notificacion = ov.TipoNotificacion.PAGO_PROCESADO
        notificacion.contenido = ov.ContenidoNotificacion(
            asunto="Pago procesado exitosamente",
            cuerpo=f"El pago con ID: {evento.pago_id} ha sido procesado exitosamente"
        )
        notificacion.id_pago = ov.IdPago(evento.pago_id)
        
        # Crear la notificación (dispara evento NotificacionCreada)
        notificacion.crear_notificacion(notificacion)
        
        # Simular envío de email
        servicio_email = ServicioEmail()
        try:
            servicio_email.enviar_email(
                destinatario=notificacion.destinatario_email.valor,
                asunto=notificacion.contenido.asunto,
                cuerpo=notificacion.contenido.cuerpo
            )
            notificacion.marcar_como_enviada()
        except Exception as e:
            notificacion.marcar_como_fallida(str(e))

    @staticmethod
    def handle_pago_rechazado(evento):
        print('===================================================================')
        print(f'¡NOTIFICACIONES: Pago rechazado detectado! ID: {evento.pago_id}')
        print('===================================================================')
        
        # Crear notificación para pago rechazado
        notificacion = Notificacion()
        notificacion.destinatario_email = ov.DestinatarioEmail("socio@aeroalpes.com")
        notificacion.tipo_notificacion = ov.TipoNotificacion.PAGO_RECHAZADO
        notificacion.contenido = ov.ContenidoNotificacion(
            asunto="Pago rechazado",
            cuerpo=f"El pago con ID: {evento.pago_id} ha sido rechazado. Motivo: {evento.motivo if hasattr(evento, 'motivo') else 'No especificado'}"
        )
        notificacion.id_pago = ov.IdPago(evento.pago_id)
        
        # Crear la notificación (dispara evento NotificacionCreada)
        notificacion.crear_notificacion(notificacion)
        
        # Simular envío de email
        servicio_email = ServicioEmail()
        try:
            servicio_email.enviar_email(
                destinatario=notificacion.destinatario_email.valor,
                asunto=notificacion.contenido.asunto,
                cuerpo=notificacion.contenido.cuerpo
            )
            notificacion.marcar_como_enviada()
        except Exception as e:
            notificacion.marcar_como_fallida(str(e))
