from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AlquilerRegistro(models.Model):
    _name = 'alquiler.registro.premium'
    _description = 'Registro de Transacciones de Alquiler'

    name = fields.Char(string='Código de Alquiler', required=True)
    fecha_inicio = fields.Date(string='Fecha de Salida', default=fields.Date.context_today)
    fecha_devolucion = fields.Date(string='Fecha Máxima Devolución')
    
    estado_alquiler = fields.Selection([
        ('activo', 'En posesión del cliente'),
        ('devuelto', 'Disponible en tienda')
    ], string='Estado', default='activo', required=True)

    pelicula_id = fields.Many2one('alquiler.pelicula.premium', string='Película Solicitada', ondelete='restrict')
    cliente_id = fields.Many2one('res.partner', string='Socio del Videoclub', required=True)

    @api.constrains('pelicula_id', 'estado_alquiler')
    def _check_disponibilidad_pelicula(self):
        for record in self:
            if record.estado_alquiler == 'activo':
                alquilada = self.search([
                    ('pelicula_id', '=', record.pelicula_id.id),
                    ('estado_alquiler', '=', 'activo'),
                    ('id', '!=', record.id)
                ])
                if alquilada:
                    raise ValidationError(f"Operación Denegada: La película '{record.pelicula_id.name}' ya se encuentra alquilada por otro cliente.")