from odoo import fields, models
class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiquetas'
    _description = 'Etiquetas de equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Etiqueta')
    descripcion = fields.Char(string='Descripción de la Etiqueta')


