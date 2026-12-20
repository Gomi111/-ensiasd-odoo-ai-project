from odoo import models, fields


class AcademicModule(models.Model):
    _name = "academic.module"
    _description = "Module universitaire"
    _rec_name = "name"
    _order = "name"

    name = fields.Char(
        string="Nom du module",
        required=True
    )

    code = fields.Char(
        string="Code du module",
        required=True
    )

    filiere_id = fields.Many2one(
        "academic.filiere",
        string="Filière",
        required=True,
        ondelete="restrict"
    )

    professor_id = fields.Many2one(
        "hr.employee",
        string="Professeur responsable"
    )

    description = fields.Text(
        string="Description"
    )

    note_ids = fields.One2many(
        "academic.note",
        "module_id",
        string="Notes"
    )

    active = fields.Boolean(
        string="Actif",
        default=True
    )