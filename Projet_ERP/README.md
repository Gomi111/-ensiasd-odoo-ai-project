🎓 Système ERP Académique & Intelligence Artificielle sous Odoo 20 — ENSIASD Taroudant

Ce dépôt contient l'ensemble des livrables techniques (code source des modules personnalisés, jeux de données bruts/nettoyés et captures d'écran de validation) réalisés dans le cadre du projet de digitalisation de la gestion scolaire de l'ENSIASD Taroudant.

👥 Membres de l'Équipe & Répartition des Tâches


Membre	Rôle & Missions Principales
[Membre 1 : MQADMI YASSMINE]
	Déploiement et administration d'Odoo 20, développement du module d'intégration IA (ensiasd_scolarite : extraction PDF via PyMuPDF + API Google Gemini), synchronisation des emplois du temps/calendrier et tests fonctionnels.
[Membre 2 : HASSOU Ismail ]
	Audit, nettoyage et normalisation des jeux de données Excel (ETL), modélisation académique (ensiasd_academic), migration des référentiels (étudiants, professeurs, notes) et configuration des droits d'accès (RBAC).
[Membre 3 :GOMI CHAIMAA ]
	Structuration du dépôt GitHub, intégration des livrables, rédaction et mise en page du rapport technique final et  validation de la qualité des données .

👥 Membres de l'Équipe & Répartition des TâchesExporter vers Sheets

📂 Structure du Dépôt

Afficher le code
Télécharger le diagramme au format SVG

⚙️ Installation et Configuration

1. Prérequis : Odoo 20 Community, Python 3.12, PostgreSQL, et les bibliothèques pymupdf, requests, pandas, openpyxl.
2. Déploiement des modules : Copier les dossiers de 02_Code_Source/ dans le répertoire custom_addons d'Odoo et redémarrer le service.
3. Configuration de l'API IA : Dans ensiasd_scolarite/models/scolarite.py, renseigner votre clé API Google Gemini :python
GEMINI_API_KEY = "VOTRE_CLE_API_GEMINI"
Utilisez le code avec précaution.
4. Activation : Mettre à jour la liste des applications en mode développeur et activer les modules.