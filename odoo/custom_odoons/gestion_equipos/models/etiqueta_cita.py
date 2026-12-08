# models/etiqueta_cita.py
from odoo import fields, models


class EtiquetaCita(models.Model):
    _name = 'consultorio.veterinario.etiqueta'
    _description = 'Etiquetas de citas veterinarias'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Etiqueta')
    descripcion = fields.Char(string='Descripción de la Etiqueta')
