# Documentation du Dataset

## 1. Présentation

Le dataset est destiné à entraîner et évaluer un chatbot intelligent d’assistance aux étudiants.

Il contient des questions formulées en langage naturel et associées à des intentions et des catégories.

## 2. Structure des données

Le dataset contient quatre colonnes :

- `text` : question de l'étudiant.
- `intent` : intention associée à la question.
- `category` : domaine fonctionnel.
- `source` : origine de la question.

## 3. Organisation des intentions

Le dataset contient 28 intentions réparties sur 6 catégories :

- Courses : 6 intentions.
- Exams : 6 intentions.
- Timetable : 5 intentions.
- Registration : 6 intentions.
- General : 4 intentions.
- OOS : 1 intention.

## 4. Sources des données

Les questions utilisées sont des exemples synthétiques créés pour représenter différentes formulations possibles des demandes étudiantes.

Elles sont identifiées par la valeur `synthetic` dans la colonne `source`.

Aucune information universitaire réelle n'est inventée ou présentée comme une donnée officielle.

## 5. Nettoyage et validation

Les opérations réalisées comprennent :

- Vérification des valeurs manquantes.
- Détection des doublons.
- Vérification de la cohérence des intentions et catégories.
- Contrôle des exemples ambigus.
- Vérification des chevauchements entre les ensembles.

Résultats de validation :
- Valeurs manquantes : 0.
- Doublons détectés : 0.
- Chevauchements entre les ensembles : 0.

## 6. Répartition des données

Le dataset final contient 790 questions.

| Ensemble | Nombre |
|---|---:|
| Train | 553 |
| Validation | 118 |
| Test | 119 |
| Total | 790 |

Les trois ensembles sont séparés afin de limiter les fuites de données pendant l'entraînement et l'évaluation.

## 7. Analyse exploratoire (EDA)

L'analyse exploratoire a permis d'étudier :
- La distribution des intentions.
- La répartition des catégories.
- Les effectifs des différents exemples.
- Les caractéristiques générales du dataset.

Les résultats sont disponibles dans le dossier `reports/` et le notebook `notebooks/eda_dataset.ipynb`.

## 8. Fichiers livrés

- `configs/intents.json`
- `data/raw/dataset_raw_v5.csv`
- `data/processed/train.csv`
- `data/processed/val.csv`
- `data/processed/test.csv`
- `src/data/validate_dataset.py`
- `src/data/eda_dataset.py`
- `split_dataset.py`
- `verify_split.py`
- `reports/eda_report.txt`
- `reports/category_distribution.png`
- `reports/intent_distribution.png`
- `notebooks/eda_dataset.ipynb`

## 9. Conclusion

Le dataset final est préparé, nettoyé, validé et séparé en trois ensembles. Il est destiné à être utilisé dans le pipeline NLP et pour l'entraînement du modèle de classification BiLSTM.