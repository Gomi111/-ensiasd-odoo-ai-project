from odoo import models, fields, api
from odoo.exceptions import UserError
import base64, requests, fitz

GEMINI_API_KEY = "VOTRE_CLE_API_GEMINI"

class EnsiasdFiliere(models.Model):
    _name = 'ensiasd.filiere'
    _description = 'Filiere ENSIASD'
    name = fields.Char(string='Nom de la Filiere', required=True)
    code = fields.Char(string='Code', required=True)
    responsable_id = fields.Many2one('hr.employee', string='Responsable')

class EnsiasdModule(models.Model):
    _name = 'ensiasd.module'
    _description = 'Module Enseigne'
    name = fields.Char(string='Intitule du Module', required=True)
    code = fields.Char(string='Code Module')
    filiere_id = fields.Many2one('ensiasd.filiere', string='Filiere', required=True)
    professeur_id = fields.Many2one('hr.employee', string='Professeur')

class EnsiasdEmploi(models.Model):
    _name = 'ensiasd.emploi'
    _description = 'Emploi du Temps'
    name = fields.Char(string='Intitule Seance', required=True)
    filiere_id = fields.Many2one('ensiasd.filiere', string='Filiere', required=True)
    module_id = fields.Many2one('ensiasd.module', string='Module', required=True)
    professeur_id = fields.Many2one('hr.employee', string='Professeur')
    date_debut = fields.Datetime(string='Debut', required=True)
    date_fin = fields.Datetime(string='Fin', required=True)
    salle = fields.Char(string='Salle')

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            self.env['calendar.event'].sudo().create({
                'name': f"[Cours] {rec.module_id.name} ({rec.filiere_id.code}) - {rec.salle or ''}",
                'start': rec.date_debut,
                'stop': rec.date_fin,
                'location': rec.salle or 'ENSIASD Taroudant',
            })
        return records

class EnsiasdExamen(models.Model):
    _name = 'ensiasd.examen'
    _description = 'Calendrier Controles et Examens'
    name = fields.Char(string='Intitule', required=True)
    type_eval = fields.Selection([('controle', 'Controle Continu'), ('examen', 'Examen Final')], string='Type', required=True)
    filiere_id = fields.Many2one('ensiasd.filiere', string='Filiere', required=True)
    module_id = fields.Many2one('ensiasd.module', string='Module', required=True)
    date_examen = fields.Datetime(string='Date et Heure', required=True)
    salle = fields.Char(string='Salle / Amphi')
    surveillant_ids = fields.Many2many('hr.employee', string='Professeurs Surveillants')

class EnsiasdNote(models.Model):
    _name = 'ensiasd.note'
    _description = 'Notes des Etudiants'
    etudiant_id = fields.Many2one('res.partner', string='Etudiant', required=True)
    module_id = fields.Many2one('ensiasd.module', string='Module', required=True)
    note_cc = fields.Float(string='Note Controle (40%)')
    note_exam = fields.Float(string='Note Examen (60%)')
    note_finale = fields.Float(string='Note Finale', compute='_compute_note_finale', store=True)

    @api.depends('note_cc', 'note_exam')
    def _compute_note_finale(self):
        for rec in self:
            rec.note_finale = round((rec.note_cc * 0.4) + (rec.note_exam * 0.6), 2)

class EnsiasdCours(models.Model):
    _name = 'ensiasd.cours'
    _description = 'Support de Cours et Resume IA'
    name = fields.Char(string='Titre du Cours', required=True)
    module_id = fields.Many2one('ensiasd.module', string='Module', required=True)
    professeur_id = fields.Many2one('hr.employee', string='Professeur')
    support_pdf = fields.Binary(string='Support de Cours (PDF)', required=True)
    nom_fichier = fields.Char(string='Nom du fichier')
    resume_ia = fields.Text(string='Resume Genere par IA', readonly=True)

    def action_generer_resume_ia(self):
        for rec in self:
            att = self.env['ir.attachment'].sudo().search([
                ('res_model', '=', 'ensiasd.cours'),
                ('res_id', '=', rec.id),
                ('res_field', '=', 'support_pdf')
            ], limit=1)
            pdf_bytes = open(att._full_path(att.store_fname), "rb").read() if (att and att.store_fname) else base64.b64decode(rec.with_context(bin_size=False).support_pdf)
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
            texte = "".join([page.get_text("text") + "\n" for page in doc[:12]])
            if len(texte.strip()) < 30:
                raise UserError("Ce PDF ne contient pas de texte extractible.")

            url = f"https://googleapis.com{GEMINI_API_KEY}"
            prompt = f"Tu es professeur a l'ENSIASD. Analyse le contenu EXACT du support de cours PDF suivant et redige un resume pedagogique detaille en francais :\n\n{texte[:10000]}"
            res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=30).json()
            if 'candidates' in res:
                rec.resume_ia = f"[Source analyse : {len(doc)} pages / {len(texte)} caracteres extraits]\n\n" + res['candidates'][0]['content']['parts'][0]['text']
            else:
                raise UserError("Erreur API Gemini.")
