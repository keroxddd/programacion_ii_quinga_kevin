# models/Marca.py
from odoo import fields, models

class Consultorio(models.Model):
    _name = 'consultorio.veterinario'
    _description = 'Consultorio veterinario'

    nombre = fields.Char(string='Nombre del consultorio', required=True)
    codigo = fields.Char(string='Código del consultorio')
    especialidad = fields.Selection([
        ('general', 'Medicina general'),
        ('cirugia', 'Cirugía'),
        ('dermatologia', 'Dermatología'),
        ('oftalmologia', 'Oftalmología'),
        ('otro', 'Otra'),
    ], string='Especialidad')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('ocupado', 'Ocupado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')
    capacidad = fields.Integer(string='Capacidad de pacientes')
    veterinario_id = fields.Many2one(
        'res.partner',
        string='Veterinario responsable',
        domain=[('is_company', '=', False)]
    )
    fecha_ultima_limpieza = fields.Datetime(string='Última limpieza')
    notas = fields.Text(string='Notas')

    cita_ids = fields.One2many(
        comodel_name='consultorio.veterinario.cita',
        inverse_name='consultorio_id',
        string='Citas del consultorio',
    )
