import sys
import os
import spacy
from spacy.cli import download


# Assurer que la racine du projet est dans le PYTHONPATH

PROJECT_ROOT = os.path.abspath(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# Vérifier / télécharger le modèle spaCy

SPACY_MODEL = "fr_core_news_md"

try:
    spacy.load(SPACY_MODEL)
except OSError:
    print(f"Téléchargement du modèle spaCy : {SPACY_MODEL}")
    download(SPACY_MODEL)


# Imports du projet
from extraction.ocr_marker import extract_text_from_pdf
from knowledge_graph.entity_extraction import extract_entities
from knowledge_graph.neo4j_connector import Neo4jConnector
from knowledge_graph.graph_builder import build_graph

from rag.graph_retriever import retrieve_entities
from rag.context_builder import build_context
from llm.llama_interface import generate_answer


PDF_PATH = "data/raw_pdfs/sample.pdf"

QUESTIONS = [
    "Qu'est-ce que le Retrieval-Augmented Generation ?",
    "Quel est le rôle de Neo4j dans un système RAG ?",
    "Pourquoi utiliser un graphe de connaissances ?",
    "Comment un graphe améliore les réponses d’un LLM ?"
]


def main():
    
    # 1. Connexion Neo4j
    connector = Neo4jConnector(
        "bolt://localhost:7687",
        "neo4j",
        "neo4j123"
    )

    
    # 2. Extraction du texte depuis le PDF
    text = extract_text_from_pdf(
        PDF_PATH,
        "data/extracted_text"
    )

    
    # 3. Extraction des entités
    entities = extract_entities(text)
    print(f"{len(entities)} entités extraites")

    
    # 4. Construction du graphe
    build_graph(connector, entities)
    print("Graphe de connaissances construit")

    
    # 5. TEST AUTOMATIQUE RAG
    print("\n===== TEST AUTOMATIQUE RAG =====")

    with connector.driver.session() as session:
        for i, question in enumerate(QUESTIONS, start=1):
            print("\n" + "=" * 60)
            print(f"Question {i}: {question}")

            # Récupération d’entités depuis le graphe
            entity_names = retrieve_entities(session, limit=5)

            # Construction du contexte
            context = build_context(entity_names)

            # Génération de la réponse
            answer = generate_answer(context, question)

            print("\nContexte utilisé :")
            print(context)

            print("\nRéponse générée :")
            print(answer)

    connector.close()
    print("\nPipeline completed successfully")


if __name__ == "__main__":
    main()