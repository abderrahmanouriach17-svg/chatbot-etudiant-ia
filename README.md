\# Chatbot intelligent d'assistance aux étudiants



Mini-projet \*Intelligence Artificielle Avancée\* (IDD S3, EST Tétouan, Dr. Chaimae Ouazri).



Chatbot qui répond aux questions des étudiants sur les \*\*cours\*\*, les \*\*examens\*\*,

l'\*\*emploi du temps\*\* et les \*\*inscriptions\*\*.



\## Pipeline

Question → prétraitement NLP → classification BiLSTM → extraction d'entités

→ Knowledge Base → réponse Streamlit.



\## Équipe

| Membre | Rôle |

|---|---|

| Abderrahmane Ouriach | Chef de projet, backend, intégration, déploiement |

| Ilyas Lamkadmi | Dataset |

| Mohamed Abrrane | NLP |

| Soufiane Boufkran | Deep Learning (BiLSTM) |

| Salah Eddin Hader | Knowledge Base, entités, interface |



\## Installation (Windows)

&#x20;   python -m venv .venv

&#x20;   .venv\\Scripts\\activate.bat

&#x20;   pip install -r requirements.txt



\## Lancement

&#x20;   streamlit run app/streamlit\_app.py



\## Documentation

\- `docs/CONTRACT.md` : interfaces entre les modules



\*Les résultats et métriques seront ajoutés après l'entraînement et l'évaluation réels.\*

