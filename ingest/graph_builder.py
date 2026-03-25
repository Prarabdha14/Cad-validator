def build_knowledge_graph():
    """Simulates Neo4j linking Rules with geometry metadata."""
    return {
        "status": "Graph Linked",
        "nodes": ["ThicknessRule", "ISO_2768", "PartXYZ"],
        "relationships": ["APPLIES_TO", "VERSION_OF"]
    }
