from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AlquilerPelicula(models.Model):
    _name = 'alquiler.pelicula.premium'
    _description = 'Películas del Videoclub'

    name = fields.Char(string='Título de la Película', required=True, help="Nombre comercial completo")
    fecha_estreno = fields.Date(string='Fecha de Lanzamiento')
    presupuesto = fields.Float(string='Presupuesto (€)', default=0.0)
    
    imagen_portada = fields.Image(string='Póster Oficial', max_width=128, max_height=128)
    
    num_alquileres = fields.Integer(string='Total Alquileres', compute='_compute_num_alquileres', store=True)
    
    actor_ids = fields.Many2many('alquiler.actor.premium', string='Reparto de Actores')
    alquiler_ids = fields.One2many('alquiler.registro.premium', 'pelicula_id', string='Historial de Alquileres')

    _sql_constraints = [
        ('name_unique', 'unique(name)', '¡Esta película ya está registrada en el catálogo del videoclub!')
    ]

    @api.constrains('presupuesto')
    def _check_presupuesto_positivo(self):
        for record in self:
            if record.presupuesto < 0:
                raise ValidationError("El presupuesto de la película no puede ser un valor negativo.")

    @api.depends('alquiler_ids')
    def _compute_num_alquileres(self):
        for record in self:
            record.num_alquileres = len(record.alquiler_ids)