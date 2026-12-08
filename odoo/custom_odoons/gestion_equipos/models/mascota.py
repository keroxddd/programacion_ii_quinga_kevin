# models/mascota.py
from odoo import fields, models


class Mascota(models.Model):
    _name = 'consultorio.veterinario.mascota'
    _description = 'Mascota (paciente veterinario)'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de ficha')
    especie = fields.Selection([
        ('perro', 'Perro'),
        ('gato', 'Gato'),
        ('ave', 'Ave'),
        ('otro', 'Otro'),
    ], string='Especie')
    raza = fields.Char(string='Raza')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    estado = fields.Selection([
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
    ], string='Estado', default='activo')

    propietario_id = fields.Many2one(
        comodel_name='res.partner',
        string='Propietario',
        required=True,
        ondelete='restrict',
        index=True,
    )
    cita_ids = fields.One2many(
        comodel_name='consultorio.veterinario.cita',
        inverse_name='mascota_id',
        string='Historial de citas',
    )
