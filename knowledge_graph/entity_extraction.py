"""
NER-based entity extraction
"""
import spacy

nlp = spacy.load("fr_core_news_md")

def extract_entities(text: str):
    doc = nlp(text)
    entities = []
    for ent in doc.ents:
        entities.append({
            "name": ent.text,
            "label": ent.label_
        })
    return entities
