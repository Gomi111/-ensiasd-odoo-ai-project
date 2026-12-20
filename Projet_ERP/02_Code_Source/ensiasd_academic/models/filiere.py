from odoo import models, fields


class AcademicFiliere(models.Model):
    _name = "academic.filiere"
    _description = "Filière académique"
    _rec_name = "name"
    _order = "name"

    name = fields.Char(
        string="Nom de la filière",
        required=True
    )

    code = fields.Char(
        string="Code",
        required=True
    )

    description = fields.Text(
        string="Description"
    )

    module_ids = fields.One2many(
        "academic.module",
        "filiere_id",
        string="Modules"
    )

    active = fields.Boolean(
        string="Active",
        default=True
    )