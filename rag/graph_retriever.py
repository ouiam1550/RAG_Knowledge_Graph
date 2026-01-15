"""
Graph-guided retrieval
"""
def retrieve_entities(tx, limit=5):
    query = """
    MATCH (e)
    RETURN e.name AS name
    LIMIT $limit
    """
    return [record["name"] for record in tx.run(query, limit=limit)]
