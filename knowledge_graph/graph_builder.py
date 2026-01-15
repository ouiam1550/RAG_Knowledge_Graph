"""
Knowledge graph construction
"""
def create_entity(tx, entity):
    label = entity["label"]
    name = entity["name"]
    query = f"MERGE (e:{label} {{name: $name}})"
    tx.run(query, name=name)

def build_graph(connector, entities):
    with connector.driver.session() as session:
        for entity in entities:
            session.execute_write(create_entity, entity)
