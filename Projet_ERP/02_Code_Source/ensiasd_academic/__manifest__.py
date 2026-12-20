
{
    "name": "ENSIASD Academic",
    "version": "1.0.0",
    "category": "Education",
    "summary": "Gestion des filières, modules et notes de l'ENSIASD",
    "description": """
        Module académique pour le projet ERP ENSIASD.
        Gestion des filières, modules universitaires et notes des étudiants.
    """,
    "author": "ENSIASD",
    "license": "LGPL-3",
    "depends": ["base", "hr"],
    "data": [
        "security/ir.access.csv",
        "views/filiere_views.xml",
        "views/module_views.xml",
        "views/note_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
    "application": True,
}
