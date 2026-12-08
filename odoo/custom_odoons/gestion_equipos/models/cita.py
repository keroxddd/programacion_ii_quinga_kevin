# models/cita.py
from odoo import fields, models


class Cita(models.Model):
    _name = 'consultorio.veterinario.cita'
    _description = 'Cita veterinaria'
    _order = 'fecha desc, id desc'

    mascota_id = fields.Many2one(
        comodel_name='consultorio.veterinario.mascota',
        string='Mascota',
        required=True,
        ondelete='restrict',
        index=True,
    )
    consultorio_id = fields.Many2one(
        comodel_name='consultorio.veterinario',
        string='Consultorio',
        required=True,
        ondelete='restrict',
        index=True,
    )
    veterinario_id = fields.Many2one(
        comodel_name='res.partner',
        string='Veterinario',
        domain=[('is_company', '=', False)],
        ondelete='restrict',
        index=True,
    )
    propietario_id = fields.Many2one(
        related='mascota_id.propietario_id',
        string='Propietario',
        readonly=True,
    )
    fecha = fields.Datetime(
        string='Fecha y hora',
        default=fields.Datetime.now,
        required=True,
    )
    motivo = fields.Char(string='Motivo de la consulta')
    diagnostico = fields.Text(string='Diagnóstico')
    estado = fields.Selection(
        [
            ('programada', 'Programada'),
            ('atendida', 'Atendida'),
            ('cancelada', 'Cancelada'),
        ],
        string='Estado',
        default='programada',
        required=True,
    )

    etiqueta_ids = fields.Many2many(
        comodel_name='consultorio.veterinario.etiqueta',
        relation='consultorio_veterinario_cita_etiqueta_rel',
        column1='cita_id',
        column2='etiqueta_id',
        string='Etiquetas',
    )
