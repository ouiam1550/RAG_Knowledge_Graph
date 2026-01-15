"""
Context construction for RAG
"""
def build_context(entity_names):
    return "\n".join(entity_names)
