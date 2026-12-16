"""Optional standalone Neo4j helper; not wired as LightRAG's graph backend."""
import os
from neo4j import GraphDatabase

class Neo4jAdapter:
    def __init__(self):
        uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        user = os.getenv("NEO4J_USER", "neo4j")
        password = os.getenv("NEO4J_PASSWORD")
        if not password:
            raise ValueError("Set NEO4J_PASSWORD in your environment.")
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def create_document_node(self, document_id: str, text: str):
        with self.driver.session() as session:
            session.run(
                "MERGE (d:Document {id: $id}) SET d.text = $text",
                id=document_id, text=text
            )

    def close(self):
        self.driver.close()
