# Livraison préparatoire pour le cours

Le ZIP fourni contenait une application Django de signalement d’incidents, un exercice local d’injection SQL et un sujet de cours. Ce fichier décrit l’état du code préparé; il ne prétend pas que les services externes ont été configurés.

## Modifications apportées

- Page d’accueil publique organisée comme un CV, avec sections compétences et projet interactif. Les renseignements personnels sont à personnaliser, car ils ne figuraient pas dans les fichiers fournis.
- Navigation vers le CV, les incidents et la connexion.
- Rôle applicatif « Incident administrators » : le registre montre tous les incidents et une permission protégée permet de les supprimer après confirmation. Un utilisateur simple reste limité à ses propres incidents.
- Commande pour préparer les deux comptes demandés. Elle lit les mots de passe depuis l’environnement, les enregistre avec le hachage Django et attribue uniquement la permission de suppression au groupe administrateur; elle retire aussi les privilèges superutilisateur de ces deux comptes.
- Le dépôt fournit déjà un workflow GitHub Actions qui exécute les tests SQLite et PostgreSQL. La connexion GitHub–Vercel déclenchant le déploiement automatique reste à configurer dans les comptes du propriétaire.

## Démarrage local Windows

À partir de ce dossier (celui qui contient `manage.py`) :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
docker compose up -d --wait db
```

Renseigner dans `.env` une clé locale générée avec `python -c "import secrets; print(secrets.token_urlsafe(50))"`. Django charge automatiquement ce fichier. Utiliser le chemin Python du venv pour les commandes :

```powershell
& .\.venv\Scripts\python.exe manage.py migrate
$reporterSecret = Read-Host 'Mot de passe du compte utilisateur' -AsSecureString
$adminSecret = Read-Host 'Mot de passe du compte administrateur applicatif' -AsSecureString
$env:INCIDENT_DESK_REPORTER_PASSWORD = [System.Net.NetworkCredential]::new('', $reporterSecret).Password
$env:INCIDENT_DESK_ADMIN_PASSWORD = [System.Net.NetworkCredential]::new('', $adminSecret).Password
& .\.venv\Scripts\python.exe manage.py create_course_accounts
Remove-Item Env:INCIDENT_DESK_REPORTER_PASSWORD, Env:INCIDENT_DESK_ADMIN_PASSWORD
& .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

La commande prépare `Nazairefabsimple` et `Nazairefabadmin`; elle peut aussi convertir ces comptes s’ils existent déjà. L’administrateur reste distinct du superutilisateur Django et n’accède pas à `/admin/`. Pour créer un superutilisateur technique séparé, utiliser `python manage.py createsuperuser`.

## À finaliser dans les comptes du propriétaire

1. Compléter le CV avec le nom, la formation, les expériences, les coordonnées et les projets réels avant déploiement.
2. Vérifier l’application et la création d’incidents sur PostgreSQL local. L’environnement de préparation n’avait pas de moteur Docker disponible; la base locale et les comptes ne sont donc pas créés ici.
3. Créer le dépôt GitHub personnel, y pousser le projet, puis vérifier le résultat du workflow `starter-tests`.
4. Créer/importer le projet Vercel et saisir les variables de production décrites dans `docs/DEPLOYMENT.md`; créer la base PostgreSQL hébergée, lancer les migrations et vérifier l’URL réellement déployée.
5. Créer les deux comptes sur la base hébergée après migration, depuis un terminal de confiance avec les variables de mot de passe définies dans cet environnement privé.
6. Le pipeline actuel est un CI de tests. L’analyse SAST, l’audit des dépendances, le scan des secrets et le DAST authentifié figurent dans les étapes de sécurité du sujet et ne sont pas présentés comme terminés.

Le sujet SQL fourni décrit un exercice vulnérable volontairement isolé. Ne pas activer `config.settings.security_lab` dans le déploiement.
