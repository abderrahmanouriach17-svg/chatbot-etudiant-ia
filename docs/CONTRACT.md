\# Contrat d'interfaces entre les modules



Statut : \*\*PROPOSITION v0.1, à valider par toute l'équipe.\*\*

Toute modification passe par Abderrahmane et doit être annoncée au groupe.



\## 1. Conventions générales

\- Python, encodage \*\*UTF-8\*\* pour tous les fichiers (CSV, JSON, code).

\- Chemins avec `pathlib.Path`, jamais de `\\` en dur.

\- Labels : `configs/intents.json` est la source unique (Ilyas). Une fois validé, il ne change plus sans prévenir Mohamed et Soufiane.

\- Intention hors périmètre : `out\_of\_scope` (catégorie `oos`).

\- Confiance : float entre 0 et 1.



\## 2. Dataset (Ilyas -> Mohamed, Soufiane)

Fichiers : `data/raw/`, `data/processed/` (`train.csv`, `val.csv`, `test.csv`).

Colonnes : `text`, `intent`, `category`, `source`.

\- `source` indique l'origine (ex. `synthetic`, `manual`, `huggingface:<nom>`).

\- Le dataset d'intentions n'est PAS la Knowledge Base.



\## 3. NLP (Mohamed -> Soufiane, backend)

\- `src/nlp/preprocess.py` : même prétraitement à l'entraînement et à l'inférence.

\- `src/nlp/vocab.py` : `PAD=0`, `UNK=1`, vocabulaire construit \*\*uniquement sur train\*\*. Méthodes : `build`, `encode`, `save`, `load`.

\- `src/nlp/dataset.py` : `IntentDataset` et DataLoaders PyTorch.



\## 4. Prédicteur (Soufiane -> backend)

```python

from src.model.predict import IntentPredictor

predictor = IntentPredictor(models\_dir="models")

result = predictor.predict(text, top\_k=3)

```

Retour (dict) :

```python

{

&#x20; "intent": str,

&#x20; "category": str,       # courses | exams | timetable | registration | general | oos

&#x20; "confidence": float,

&#x20; "top\_k": \[{"intent": str, "category": str, "confidence": float}, ...],

&#x20; "is\_oos": bool

}

```

Artefacts attendus dans `models/` : poids, vocabulaire, mapping des labels, configuration, seuil de confiance, métriques. Chargement possible sur \*\*CPU\*\*.



\## 5. Extraction d'entités (Salah -> backend)

```python

from src.kb.entities import extract\_entities

entities = extract\_entities(text)

```

Retour : dict. Clés possibles (absentes si non trouvées) :

`course`, `day`, `date`, `group`, `exam\_type`.



\## 6. Knowledge Base (Salah -> backend)

```python

from src.kb.knowledge\_base import KnowledgeBase

kb = KnowledgeBase(data\_dir="data/kb")

res = kb.answer(intent, entities)

```

Retour (dict) :

```python

{

&#x20; "status": str,         # found | missing\_info | not\_found | ambiguous

&#x20; "text": str,           # réponse ou message clair

&#x20; "missing": list\[str],  # précisions demandées (ex. \["course"])

&#x20; "source": str | None   # origine de l'information

}

```

Règles : aucune date, salle, note, procédure ou frais inventés. Les données fictives de démonstration sont signalées comme telles.



\## 7. Moteur du chatbot (Abderrahmane -> interface)

```python

from src.chatbot.engine import ChatbotEngine

engine = ChatbotEngine(predictor, extract\_entities, kb)

out = engine.respond(message, session)

```

`session` : dict (historique, dernière intention, dernières entités).

Retour (dict) :

```python

{

&#x20; "text": str,

&#x20; "intent": str,

&#x20; "category": str,

&#x20; "confidence": float,

&#x20; "status": str,   # ok | missing\_info | not\_found | ambiguous | low\_confidence | out\_of\_scope | error

&#x20; "top\_k": list

}

```



\## 8. Workflow Git

\- Branches : `main` (stable) <- `develop` <- `feature/<nom>`.

\- Après une tâche testée : `git add`, `git commit`, `git push`, puis Pull Request vers `develop`.

\- Abderrahmane relit et fusionne. Personne ne pousse directement sur `main`.



\## 9. Règles anti-fuite

\- Vocabulaire et augmentation : \*\*train uniquement\*\*.

\- Seuil de confiance réglé sur \*\*validation\*\*, jamais sur test.

\- Métriques annoncées uniquement après exécution réelle.

