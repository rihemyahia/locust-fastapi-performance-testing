# Test de performance d'une application FastAPI avec Locust

## 1. Présentation du projet

Ce projet consiste à utiliser Locust pour réaliser des tests de charge et de performance sur une application FastAPI développée lors du TP3.

L'objectif est de simuler plusieurs utilisateurs qui accèdent simultanément à l'API afin d'évaluer ses performances.

## 2. Technologies utilisées

- Python
- FastAPI
- Uvicorn
- Locust

## 3. Installation

Créer un environnement virtuel :

```bash
python -m venv venv
```

Activer l'environnement virtuel :

```bash
venv\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## 4. Lancement de l'application

Depuis le dossier TP3, lancer l'application FastAPI :

```bash
uvicorn main:app --reload
```

Depuis le dossier du projet Locust, lancer Locust :

```bash
locust -f locustfile.py --host http://127.0.0.1:8000
```

Ouvrir ensuite le navigateur à l'adresse :

http://localhost:8089

## 5. Réalisation des tests de charge

Deux tests ont été réalisés :

- Test 1 : 10 utilisateurs virtuels avec un taux de lancement de 2 utilisateurs par seconde.
- Test 2 : 50 utilisateurs virtuels avec un taux de lancement de 5 utilisateurs par seconde.

## 6. Résultats obtenus

| Indicateur | Test 1 | Test 2 |
|---|---:|---:|
| Nombre d'utilisateurs | 10 | 50 |
| Nombre de requêtes | 167 | 1568 |
| Requêtes échouées | 0 | 0 |
| Temps de réponse moyen | 9,84 ms | 6,28 ms |
| Requêtes par seconde | 4,9 | 25 |

## 7. Conclusion

Les tests montrent que l'application FastAPI a répondu correctement aux deux niveaux de charge testés, sans aucune requête échouée.

Locust a permis de mesurer les temps de réponse, le débit et le nombre d'erreurs afin d'évaluer le comportement de l'application sous différentes charges.