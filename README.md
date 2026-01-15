# Graph-based RAG System (Knowledge Graph + LLM)

##  Description du projet

Ce projet implémente un **système RAG (Retrieval-Augmented Generation) guidé par un graphe de connaissances**, combinant :

*  **Extraction automatique d’informations depuis des documents PDF** (texte + OCR)
*  **Construction d’un graphe de connaissances** dans **Neo4j**
*  **Recherche contextuelle** basée sur le graphe et des embeddings
*  **Génération de réponses** à l’aide d’un **LLM accessible en ligne (Mistral via Hugging Face Inference API)**

L’objectif est de fournir des réponses pertinentes et contextualisées à des questions utilisateurs, en s’appuyant à la fois sur des documents sources et sur un graphe sémantique structuré.

---

##  Architecture générale

1. **Extraction** :

   * Extraction du texte depuis des fichiers PDF
   * OCR pour les documents scannés

2. **NLP & Structuration** :

   * Extraction d’entités nommées avec **spaCy (fr_core_news_md)**
   * Création de nœuds et relations dans **Neo4j**

3. **Indexation & RAG** :

   * Récupération d’entités depuis le graphe
   * Construction d’un contexte pertinent
   * Génération de réponses via un **LLM**

---

##  Arborescence du projet

```
knowledge_graph_rag/
│
├── app.py                  # Point d’entrée principal
├── requirements.txt        # Dépendances Python
├── extraction/             # Extraction PDF / OCR
├── knowledge_graph/        # Connexion et construction Neo4j
├── embeddings/             # Gestion des embeddings
├── rag/                    # Pipeline RAG et tests
├── llm/                    # Interface LLM (Hugging Face)
├── data/                   # Données (PDF, texte extrait)
└── README.md
```

---

##  Prérequis

* **Python 3.9+**
* **Neo4j Desktop ou Neo4j Server**
* Compte **Hugging Face** (gratuit)
* Système Windows / Linux / macOS

---

##  Token du Hugging face

 HF_TOKEN= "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"
```

Redémarrer le terminal après la commande.

---

##  Installation

###  Cloner le projet

```bash
git clone https://github.com/ouiam1550/RAG_Knowledge_Graph.git
cd RAG_Knowledge_Graph
```

###  Créer un environnement virtuel

```bash
python -m venv venv
venv\Scripts\activate
```

###  Installer les dépendances

```bash
pip install -r requirements.txt
```

###  Télécharger le modèle spaCy (français)

```bash
python -m spacy download fr_core_news_md
```

---

##  Configuration Neo4j

* Lancer Neo4j
* Créer une base de données locale
* Renseigner les identifiants dans le code :

```python
Neo4jConnector(
    uri="bolt://localhost:7687",
    user="neo4j",
    password="votre_mot_de_passe"
)
```

---

##  Exécution du projet

### Lancer le pipeline complet (Extraction → Graphe → RAG)

```bash
python app.py
```

Le pipeline effectue automatiquement :

1. Extraction du texte depuis les PDF
2. Extraction des entités
3. Construction du graphe Neo4j
4. Récupération du contexte
5. Génération des réponses via le LLM

---

##  Exemple de sortie

```
Question : Qu’est-ce que le RAG ?

Contexte utilisé :
- Entité : Retrieval-Augmented Generation
- Entité : Knowledge Graph

Réponse générée :
Le RAG est une approche combinant la recherche d’informations et la génération de texte...
```

---

##  Sécurité

* Les clés API sont gérées via des **variables d’environnement**
* Aucun secret n’est stocké dans le dépôt GitHub

---

##  Perspectives d’amélioration

* Ajout d’une interface web (Streamlit / FastAPI)
* Enrichissement automatique du graphe
* Support multilingue
* Optimisation des requêtes Cypher

---

##  Auteur

**Ouiam Hendor**
Projet académique – Système RAG guidé par un graphe de connaissances

---


