# FastAPI Pokémon API

Une API REST simple et efficace pour gérer une base de données de Pokémon, construite avec **FastAPI**.

## Caractéristiques

- **Opérations CRUD complètes** : Créer, lire, mettre à jour et supprimer des Pokémons
- **Gestion de données persistantes** : Stockage des données en JSON
- **Validation des données** : avec Pydantic et dataclasses
- **Documentation interactive** : Swagger UI intégrée
- **Gestion des erreurs** : Codes HTTP appropriés (404, 409, etc.)

## Installation

### Prérequis
- Python 3.12+
- pip ou conda

### Étapes

1. **Cloner ou naviguer dans le répertoire du projet** :
   ```bash
   cd /home/mrik792/Documents/Formation-python/projets/Fastapi
   ```

2. **Créer et activer un environnement virtuel** :
   ```bash
   python -m venv env
   source env/bin/activate  # Sur Windows: env\Scripts\activate
   ```

3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```
   Ou installer directement :
   ```bash
   pip install fastapi uvicorn
   ```

## Endpoints disponibles

### Obtenir des informations générales

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| **GET** | `/total_pokemons` | Nombre total de Pokémon |
| **GET** | `/types` | Liste de tous les types uniques |

### Opérations sur les Pokémon

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| **GET** | `/pokemons` | Obtenir tous les Pokémon |
| **GET** | `/pokemon/{id}` | Obtenir un Pokémon par son ID |
| **POST** | `/pokemon/` | Créer un nouveau Pokémon |
| **PUT** | `/pokemon/{id}` | Mettre à jour un Pokémon |
| **DELETE** | `/pokemon/{id}` | Supprimer un Pokémon |

## 🔧 Utilisation

### Démarrer le serveur

```bash
uvicorn main:app --reload
```

L'API sera accessible à :
- **API** : http://localhost:8000
- **Documentation interactive** : http://localhost:8000/docs
- **Documentation alternative** : http://localhost:8000/redoc

### Exemples de requêtes

#### Obtenir tous les Pokémon
```bash
curl http://localhost:8000/pokemons
```

#### Obtenir un Pokémon spécifique
```bash
curl http://localhost:8000/pokemon/1
```

#### Créer un nouveau Pokémon
```bash
curl -X POST http://localhost:8000/pokemon/ \
  -H "Content-Type: application/json" \
  -d '{
    "id": 152,
    "name": "Chikorita",
    "types": ["Grass"],
    "total": 318,
    "hp": 45,
    "attack": 49,
    "defense": 49,
    "attack_special": 65,
    "defense_special": 65,
    "speed": 45
  }'
```

#### Mettre à jour un Pokémon
```bash
curl -X PUT http://localhost:8000/pokemon/1 \
  -H "Content-Type: application/json" \
  -d '{
    "id": 1,
    "name": "Bulbasaur",
    "types": ["Grass", "Poison"],
    "total": 318,
    "hp": 50,
    "attack": 49,
    "defense": 49,
    "attack_special": 65,
    "defense_special": 65,
    "speed": 45
  }'
```

#### Supprimer un Pokémon
```bash
curl -X DELETE http://localhost:8000/pokemon/1
```

## Structure du projet

```
Fastapi/
├── main.py              # Application FastAPI principale
├── pokemons.json        # Base de données des Pokémon
├── requirements.txt     # Dépendances du projet
├── .gitignore          # Fichiers ignorés par Git
└── README.md           # Ce fichier
```

## Modèle de données

```python
class Pokemon:
    id: int                    # Identifiant unique
    name: str                  # Nom du Pokémon
    types: list[str]          # Types du Pokémon
    total: int                # Statistiques totales
    hp: int                   # Points de vie
    attack: int               # Attaque
    defense: int              # Défense
    attack_special: int       # Attaque Spéciale
    defense_special: int      # Défense Spéciale
    speed: int                # Vitesse
    evolution_id: int|None    # ID du Pokémon évolution (optionnel)
```

## Notes

- Les données sont sauvegardées automatiquement dans `pokemons.json` à chaque modification
- Les IDs doivent être positifs (validation via `Path(ge=1)`)
- La suppression d'un Pokémon est définitive
- Pas de doublon d'ID : une tentative de création avec un ID existant retournera une erreur 409

## Technologies utilisées

- **FastAPI** : Framework web moderne et performant
- **Pydantic** : Validation des données
- **Uvicorn** : Serveur ASGI
- **JSON** : Stockage des données

## Ressources

- [Documentation FastAPI](https://fastapi.tiangolo.com/)
- [Documentation Uvicorn](https://www.uvicorn.org/)

## Licence

Ce projet est fourni à titre d'exemple éducatif.

---

**Créé pour apprendre FastAPI**
