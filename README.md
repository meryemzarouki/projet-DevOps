# Projet DevOps – Flask REST API (gestion des utilisateurs)

API REST simple développée avec Flask pour gérer des utilisateurs (ajouter, afficher, modifier, supprimer).
L'application sert de base à une chaîne DevOps complète : **tests automatiques, intégration continue (CI), conteneurisation Docker et publication de l'image**.

> Projet de départ : [NoamCohen12/flask-rest-api](https://github.com/NoamCohen12/flask-rest-api), adapté et complété par notre équipe.

## Fonctionnalités

| Méthode | Route | Description |
|---|---|---|
| GET | `/` | Message de vérification : "Flask API is running" |
| GET | `/health` | Contrôle de santé (`{"status": "ok"}`), utile pour Docker et la CI/CD |
| GET | `/users` | Liste de tous les utilisateurs |
| GET | `/users/<id>` | Un utilisateur par son identifiant (404 s'il n'existe pas) |
| POST | `/users` | Ajoute un utilisateur. Corps JSON : `{"name": "Ahmed"}` (400 si `name` manque ou est vide) |
| PUT | `/users/<id>` | Modifie le nom d'un utilisateur (404 s'il n'existe pas, 400 si le corps est invalide) |
| DELETE | `/users/<id>` | Supprime un utilisateur (404 s'il n'existe pas) |

Les identifiants sont uniques, même après une suppression.

## Prérequis

- Python 3.12 (version utilisée dans la CI)
- Git
- Docker (optionnel, pour lancer le conteneur)

## Lancer l'application en local

```bash
git clone https://github.com/meryemzarouki/projet-DevOps.git
cd projet-DevOps

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
python app.py
```

L'API écoute sur le **port 5000** : <http://localhost:5000/users>

## Exemples d'utilisation

Sous Windows (CMD), les guillemets du JSON doivent être échappés :

```bash
# Santé
curl http://localhost:5000/health

# Lister
curl http://localhost:5000/users

# Ajouter
curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d "{\"name\":\"Ahmed\"}"

# Modifier
curl -X PUT http://localhost:5000/users/1 -H "Content-Type: application/json" -d "{\"name\":\"Noam Cohen\"}"

# Supprimer
curl -X DELETE http://localhost:5000/users/1
```

## Tests

Les tests utilisent `pytest` et se trouvent dans le dossier `tests/` :

| Fichier | Contenu |
|---|---|
| `tests/test_app.py` | Test de la page d'accueil et d'un cycle CRUD complet |
| `tests/test_crud.py` | Tests unitaires de chaque opération CRUD et des erreurs 404 |
| `tests/test_validation.py` | Validation du champ `name`, ids uniques, route `/health` |
| `tests/conftest.py` | Remet la liste d'utilisateurs à zéro avant chaque test |

```bash
pip install -r requirements-dev.txt
pytest
```

## Docker

```bash
docker build -t flask-rest-api .
docker run -p 5000:5000 flask-rest-api
```

L'image est basée sur `python:3.10-slim` et expose le port 5000.

## CI/CD (GitHub Actions)

Le workflow `.github/workflows/ci-cd.yml` se déclenche à chaque `push` sur `main` ou `pipeline`, et à chaque Pull Request vers `main` :

1. **test** : installe les dépendances et lance `pytest` (Python 3.12).
2. **docker** : si les tests passent, construit l'image Docker. Sur `main`, l'image est publiée sur GitHub Container Registry :
   `ghcr.io/meryemzarouki/projet-devops:latest`

## Structure du projet

```
projet-DevOps/
├── .github/workflows/
│   └── ci-cd.yml            # Pipeline CI/CD
├── tests/
│   ├── conftest.py
│   ├── test_app.py
│   ├── test_crud.py
│   └── test_validation.py
├── app.py                   # Application Flask
├── Dockerfile               # Conteneurisation
├── requirements.txt         # Dépendances de l'application
├── requirements-dev.txt     # Dépendances de développement (pytest)
├── pytest.ini               # Configuration de pytest
└── README.md
```

## Équipe

| Rôle | Responsabilité | Membre |
|---|---|---|
| Application Flask | Récupération du projet, compréhension du code, tests CRUD, adaptation | Meryem Zarouki
| CI/CD | Pipeline GitHub Actions (tests, build, publication) | Wian Berra
| Docker / déploiement | Conteneurisation et déploiement | Wissal mokdad

## Limites

- Les données sont stockées **en mémoire** : elles sont réinitialisées à chaque redémarrage (pas de base de données).
- Le serveur Flask intégré est destiné au développement, pas à la production.
