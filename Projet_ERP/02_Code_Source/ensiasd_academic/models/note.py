from odoo import models, fields, api
from odoo.exceptions import ValidationError


class AcademicNote(models.Model):
    _name = "academic.note"
    _description = "Notes des étudiants"
    _rec_name = "student_id"
    _order = "student_id"

    student_id = fields.Many2one(
        "res.partner",
        string="Étudiant",
        required=True,
        ondelete="restrict"
    )

    module_id = fields.Many2one(
        "academic.module",
        string="Module",
        required=True,
        ondelete="restrict"
    )

    control_grade = fields.Float(
        string="Note contrôle /20",
        digits=(5, 2)
    )

    exam_grade = fields.Float(
        string="Note examen /20",
        digits=(5, 2)
    )

    final_grade = fields.Float(
        string="Note finale /20",
        compute="_compute_final_grade",
        store=True,
        digits=(5, 2)
    )

    @api.depends("control_grade", "exam_grade")
    def _compute_final_grade(self):
        for record in self:
            if record.control_grade is not False and record.exam_grade is not False:
                record.final_grade = (
                    record.control_grade * 0.40
                    + record.exam_grade * 0.60
                )
            else:
                record.final_grade = False

    @api.constrains("control_grade", "exam_grade")
    def _check_grades(self):
        for record in self:
            for grade in (record.control_grade, record.exam_grade):
                if grade < 0 or grade > 20:
                    raise ValidationError(
                        "Les notes doivent être comprises entre 0 et 20."
                    )