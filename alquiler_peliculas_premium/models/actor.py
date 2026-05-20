from odoo import models, fields

class AlquilerActor(models.Model):
    _name = 'alquiler.actor.premium'
    _description = 'Actores de la Academia'

    name = fields.Char(string='Nombre Completo', required=True)
    nacionalidad = fields.Char(string='Nacionalidad')
    
    rango_popularidad = fields.Selection([
        ('star', 'Estrella de Hollywood'),
        ('mainstream', 'Actor/Actriz Consolidado'),
        ('indie', 'Cine Independiente'),
        ('debut', 'Promesa Debutante')
    ], string='Rango / Categoría', default='mainstream', help="Clasificación interna para la contratación")
    
    pelicula_ids = fields.Many2many('alquiler.pelicula.premium', string='Filmografía en el Sistema')