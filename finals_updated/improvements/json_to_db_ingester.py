#!/usr/bin/env python3
"""
JSON to Database Ingestion System

Phase 2 of 2-phase ingestion system:
1. Load patterns_and_relationships.json
2. Store patterns in Vector DB (ChromaDB)
3. Store relationships in Graph DB (Neo4j)
4. Create edges based on existing Graph DB relationship types

Relationship Types (from existing Graph DB):
- NAVIGATES_TO: Component navigation flows
- IMPORTS: Module imports
- CONTAINS: Parent-child relationships
- TESTS: Test covers component
- MODIFIES: PR modifies component
- AFFECTS: PR affects test
- TRIGGERS: Event handlers
- VALIDATES: Field validation
- RENDERS: Component rendering
- FETCHES: API calls
- USES: Component usage
- WAITS_FOR: Element becomes available
- OPENS_MODAL: Button click opens modal
- CLOSES_MODAL: Button/action closes modal
- DISABLES_BUTTON: Validation fails disables button
- ENABLES_BUTTON: Validation passes enables button
- REQUIRES_FIELD: Button activation depends on field
- SUBMITS_FORM: Form submission
- SELECTOR: CSS/XPath targeting
- SHOWS_NOTIFICATION: User notifications

Usage:
    python json_to_db_ingester.py --input patterns_and_relationships.json
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import chromadb
from neo4j import GraphDatabase

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JSONToDBIngestionSystem:
    """
    Loads patterns and relationships from JSON and stores in Vector + Graph DB

    Architecture:
    Vector DB (ChromaDB):
    - Collection: patterns (pattern data with regex)
    - Collection: selectors (CSS/XPath selectors)
    - Collection: cross_file_relationships (relationships spanning files)

    Graph DB (Neo4j):
    - Nodes: Component, Pattern, Element, Relationship
    - Edges: Uses relationship types from Graph DB schema
    """

    def __init__(self,
                 json_path: str = "./patterns_and_relationships.json",
                 vector_db_path: str = "./vector_db",
                 neo4j_uri: str = "bolt://localhost:7687",
                 neo4j_user: str = "neo4j",
                 neo4j_password: str = "password"):
        """
        Initialize ingestion system

        Args:
            json_path: Path to patterns_and_relationships.json
            vector_db_path: Path to ChromaDB storage
            neo4j_uri: Neo4j connection URI
            neo4j_user: Neo4j username
            neo4j_password: Neo4j password
        """
        self.json_path = Path(json_path)
        self.vector_db_path = vector_db_path

        # Load JSON data
        self.data = self._load_json_data()

        # Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(path=vector_db_path)

        # Create collections
        self.patterns_collection = self.chroma_client.get_or_create_collection(
            name="patterns",
            metadata={"description": "LLM-discovered patterns with regex"}
        )
        self.selectors_collection = self.chroma_client.get_or_create_collection(
            name="selectors",
            metadata={"description": "CSS/XPath selectors for element targeting"}
        )
        self.relationships_collection = self.chroma_client.get_or_create_collection(
            name="relationships",
            metadata={"description": "Relationships between patterns and elements"}
        )

        # Initialize Neo4j
        try:
            self.neo4j_driver = GraphDatabase.driver(
                neo4j_uri,
                auth=(neo4j_user, neo4j_password)
            )
            self._verify_neo4j_connection()
            self._create_neo4j_constraints()
            logger.info("✅ Neo4j connection established")
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            self.neo4j_driver = None

        logger.info("🚀 JSON to DB Ingestion System initialized")

    def _load_json_data(self) -> Dict[str, Any]:
        """Load JSON data from file"""
        if not self.json_path.exists():
            logger.error(f"JSON file not found: {self.json_path}")
            raise FileNotFoundError(f"JSON file not found: {self.json_path}")

        with open(self.json_path, 'r') as f:
            data = json.load(f)

        logger.info(f"📂 Loaded JSON from {self.json_path}")
        logger.info(f"   Patterns: {len(data.get('patterns', {}))}")
        logger.info(f"   Relationships: {len(data.get('relationships', {}))}")
        logger.info(f"   Selectors: {len(data.get('selectors', {}))}")

        return data

    def _verify_neo4j_connection(self):
        """Verify Neo4j connection"""
        with self.neo4j_driver.session() as session:
            session.run("RETURN 1")

    def _create_neo4j_constraints(self):
        """Create Neo4j constraints for nodes"""
        constraints = [
            "CREATE CONSTRAINT pattern_id_unique IF NOT EXISTS FOR (p:Pattern) REQUIRE p.id IS UNIQUE",
            "CREATE CONSTRAINT element_id_unique IF NOT EXISTS FOR (e:Element) REQUIRE e.id IS UNIQUE",
            "CREATE CONSTRAINT file_id_unique IF NOT EXISTS FOR (f:File) REQUIRE f.path IS UNIQUE",
            "CREATE INDEX pattern_file_path IF NOT EXISTS FOR (p:Pattern) ON (p.file_path)",
            "CREATE INDEX selector_element_type IF NOT EXISTS FOR (s:Selector) ON (s.element_type)",
        ]

        with self.neo4j_driver.session() as session:
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.debug(f"Constraint: {e}")

    def ingest_to_vector_db(self) -> Dict[str, Any]:
        """
        Ingest patterns, selectors, and relationships to Vector DB

        Returns:
            Ingestion statistics
        """
        logger.info("=" * 80)
        logger.info("📦 INGESTING TO VECTOR DB (ChromaDB)")
        logger.info("=" * 80)

        stats = {
            "patterns_stored": 0,
            "selectors_stored": 0,
            "relationships_stored": 0,
            "errors": []
        }

        # Store patterns
        for pattern_id, pattern_data in self.data.get("patterns", {}).items():
            try:
                # Create document content
                doc_content = f"Pattern: {pattern_data.get('description', '')}\n"
                doc_content += f"Category: {pattern_data.get('category', '')}\n"
                doc_content += f"Importance: {pattern_data.get('importance', '')}\n"
                doc_content += f"Regex: {pattern_data.get('regex_pattern', '')}\n"
                doc_content += f"Files: {', '.join(pattern_data.get('files_found', []))}"

                metadata = {
                    "pattern_id": pattern_id,
                    "regex_pattern": pattern_data.get("regex_pattern", ""),
                    "category": pattern_data.get("category", ""),
                    "importance": pattern_data.get("importance", ""),
                    "description": pattern_data.get("description", ""),
                    "file_path": pattern_data.get("file_path", ""),
                    "line_number": pattern_data.get("line_number", 0),
                    "occurrence_count": pattern_data.get("occurrence_count", 1),
                    "files_found_count": len(pattern_data.get("files_found", [])),
                    "files_found": ",".join(pattern_data.get("files_found", [])),  # Convert list to string
                    "examples_count": len(pattern_data.get("examples", [])),
                    "examples": " | ".join(pattern_data.get("examples", []))  # Join examples with separator
                }

                self.patterns_collection.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[pattern_id]
                )

                stats["patterns_stored"] += 1

            except Exception as e:
                stats["errors"].append({"type": "pattern", "id": pattern_id, "error": str(e)})

        logger.info(f"✅ Patterns stored: {stats['patterns_stored']}")

        # Store selectors
        for selector_id, selector_data in self.data.get("selectors", {}).items():
            try:
                doc_content = f"Selector: {selector_data.get('selector_value', '')}\n"
                doc_content += f"Type: {selector_data.get('selector_type', '')}\n"
                doc_content += f"Element: {selector_data.get('element_type', '')}\n"
                doc_content += f"Pattern: {selector_data.get('pattern_id', '')}"

                metadata = {
                    "selector_id": selector_id,
                    "pattern_id": selector_data.get("pattern_id", ""),
                    "selector_type": selector_data.get("selector_type", ""),
                    "selector_value": selector_data.get("selector_value", ""),
                    "element_type": selector_data.get("element_type", ""),
                    "text_content": selector_data.get("text_content", ""),
                    "file_path": selector_data.get("file_path", ""),
                    "line_number": selector_data.get("line_number", 0)
                }

                self.selectors_collection.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[selector_id]
                )

                stats["selectors_stored"] += 1

            except Exception as e:
                stats["errors"].append({"type": "selector", "id": selector_id, "error": str(e)})

        logger.info(f"✅ Selectors stored: {stats['selectors_stored']}")

        # Store relationships
        for rel_id, rel_data in self.data.get("relationships", {}).items():
            try:
                doc_content = f"Relationship: {rel_data.get('type', '')}\n"
                doc_content += f"Source: {rel_data.get('source_pattern_id', '')}\n"
                doc_content += f"Target: {rel_data.get('target_pattern_id', '')}\n"
                doc_content += f"Condition: {rel_data.get('condition', '')}\n"
                doc_content += f"Cross-file: {rel_data.get('cross_file', False)}"

                metadata = {
                    "relationship_id": rel_id,
                    "type": rel_data.get("type", ""),
                    "source_pattern_id": rel_data.get("source_pattern_id", ""),
                    "target_pattern_id": rel_data.get("target_pattern_id", ""),
                    "condition": rel_data.get("condition", ""),
                    "cross_file": rel_data.get("cross_file", False),
                    "source_file": rel_data.get("source_file", ""),
                    "target_file": rel_data.get("target_file", ""),
                    "description": rel_data.get("description", "")
                }

                self.relationships_collection.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[rel_id]
                )

                stats["relationships_stored"] += 1

            except Exception as e:
                stats["errors"].append({"type": "relationship", "id": rel_id, "error": str(e)})

        logger.info(f"✅ Relationships stored: {stats['relationships_stored']}")
        logger.info(f"❌ Errors: {len(stats['errors'])}")

        return stats

    def ingest_to_graph_db(self) -> Dict[str, Any]:
        """
        Ingest patterns and relationships to Graph DB (Neo4j)

        Creates nodes and edges using existing Graph DB relationship types

        Returns:
            Ingestion statistics
        """
        if not self.neo4j_driver:
            logger.error("❌ Neo4j not connected - skipping graph DB ingestion")
            return {"error": "neo4j_not_connected"}

        logger.info("=" * 80)
        logger.info("🔗 INGESTING TO GRAPH DB (Neo4j)")
        logger.info("=" * 80)

        stats = {
            "pattern_nodes_created": 0,
            "file_nodes_created": 0,
            "relationship_edges_created": 0,
            "cross_file_edges_created": 0,
            "errors": []
        }

        with self.neo4j_driver.session() as session:
            # Create File nodes
            files_seen = set()
            for pattern_id, pattern_data in self.data.get("patterns", {}).items():
                file_path = pattern_data.get("file_path", "")
                if file_path and file_path not in files_seen:
                    try:
                        session.run("""
                            MERGE (f:File {path: $file_path})
                            SET f.processed_at = $timestamp
                        """, file_path=file_path, timestamp=datetime.now().isoformat())
                        files_seen.add(file_path)
                        stats["file_nodes_created"] += 1
                    except Exception as e:
                        stats["errors"].append({"type": "file_node", "path": file_path, "error": str(e)})

            logger.info(f"✅ File nodes created: {stats['file_nodes_created']}")

            # Create Pattern nodes
            for pattern_id, pattern_data in self.data.get("patterns", {}).items():
                try:
                    session.run("""
                        MERGE (p:Pattern {id: $pattern_id})
                        SET p.regex_pattern = $regex_pattern,
                            p.category = $category,
                            p.importance = $importance,
                            p.description = $description,
                            p.file_path = $file_path,
                            p.line_number = $line_number,
                            p.occurrence_count = $occurrence_count,
                            p.created_at = $timestamp
                    """, pattern_id=pattern_id,
                        regex_pattern=pattern_data.get("regex_pattern", ""),
                        category=pattern_data.get("category", ""),
                        importance=pattern_data.get("importance", ""),
                        description=pattern_data.get("description", ""),
                        file_path=pattern_data.get("file_path", ""),
                        line_number=pattern_data.get("line_number", 0),
                        occurrence_count=pattern_data.get("occurrence_count", 1),
                        timestamp=datetime.now().isoformat())

                    stats["pattern_nodes_created"] += 1

                except Exception as e:
                    stats["errors"].append({"type": "pattern_node", "id": pattern_id, "error": str(e)})

            logger.info(f"✅ Pattern nodes created: {stats['pattern_nodes_created']}")

            # Create Selector nodes
            selector_nodes_created = 0
            for selector_id, selector_data in self.data.get("selectors", {}).items():
                try:
                    session.run("""
                        MERGE (s:Selector {id: $selector_id})
                        SET s.selector_type = $selector_type,
                            s.selector_value = $selector_value,
                            s.element_type = $element_type,
                            s.text_content = $text_content,
                            s.file_path = $file_path,
                            s.line_number = $line_number,
                            s.created_at = $timestamp
                    """, selector_id=selector_id,
                        selector_type=selector_data.get("selector_type", ""),
                        selector_value=selector_data.get("selector_value", ""),
                        element_type=selector_data.get("element_type", ""),
                        text_content=selector_data.get("text_content", ""),
                        file_path=selector_data.get("file_path", ""),
                        line_number=selector_data.get("line_number", 0),
                        timestamp=datetime.now().isoformat())

                    selector_nodes_created += 1

                except Exception as e:
                    stats["errors"].append({"type": "selector_node", "id": selector_id, "error": str(e)})

            logger.info(f"✅ Selector nodes created: {selector_nodes_created}")

            # Create Relationship edges (using existing Graph DB types)
            relationship_types_mapping = {
                "NAVIGATES_TO": "NAVIGATES_TO",
                "IMPORTS": "IMPORTS",
                "CONTAINS": "CONTAINS",
                "TRIGGERS": "TRIGGERS",
                "VALIDATES": "VALIDATES",
                "RENDERS": "RENDERS",
                "FETCHES": "FETCHES",
                "USES": "USES",
                "WAITS_FOR": "WAITS_FOR",
                "OPENS_MODAL": "OPENS_MODAL",
                "CLOSES_MODAL": "CLOSES_MODAL",
                "DISABLES_BUTTON": "DISABLES_BUTTON",
                "ENABLES_BUTTON": "ENABLES_BUTTON",
                "REQUIRES_FIELD": "REQUIRES_FIELD",
                "SUBMITS_FORM": "SUBMITS_FORM",
                "SELECTOR": "SELECTOR",
                "SHOWS_NOTIFICATION": "SHOWS_NOTIFICATION"
            }

            for rel_id, rel_data in self.data.get("relationships", {}).items():
                rel_type = rel_data.get("type", "")
                source_id = rel_data.get("source_pattern_id", "")
                target_id = rel_data.get("target_pattern_id", "")

                if not rel_type or not source_id:
                    continue

                # Map to Graph DB relationship type
                graph_rel_type = relationship_types_mapping.get(rel_type)

                if not graph_rel_type:
                    logger.warning(f"⚠️  Unknown relationship type: {rel_type}")
                    continue

                try:
                    # Create relationship between patterns
                    if target_id.startswith("pattern_"):
                        session.run(f"""
                            MATCH (source:Pattern {{id: $source_id}})
                            MATCH (target:Pattern {{id: $target_id}})
                            MERGE (source)-[r:{graph_rel_type}]->(target)
                            SET r.condition = $condition,
                                r.cross_file = $cross_file,
                                r.source_file = $source_file,
                                r.target_file = $target_file,
                                r.description = $description,
                                r.created_at = $timestamp
                        """, source_id=source_id,
                            target_id=target_id,
                            condition=rel_data.get("condition", ""),
                            cross_file=rel_data.get("cross_file", False),
                            source_file=rel_data.get("source_file", ""),
                            target_file=rel_data.get("target_file", ""),
                            description=rel_data.get("description", ""),
                            timestamp=datetime.now().isoformat())

                        if rel_data.get("cross_file", False):
                            stats["cross_file_edges_created"] += 1

                    stats["relationship_edges_created"] += 1

                except Exception as e:
                    stats["errors"].append({"type": "relationship_edge", "id": rel_id, "error": str(e)})

            logger.info(f"✅ Relationship edges created: {stats['relationship_edges_created']}")
            logger.info(f"✅ Cross-file edges: {stats['cross_file_edges_created']}")
            logger.info(f"❌ Errors: {len(stats['errors'])}")

        return stats

    def run_full_ingestion(self) -> Dict[str, Any]:
        """
        Run complete ingestion to both Vector DB and Graph DB

        Returns:
            Complete statistics
        """
        logger.info("=" * 80)
        logger.info("🚀 FULL INGESTION: JSON → Vector DB + Graph DB")
        logger.info("=" * 80)
        logger.info(f"📂 Input: {self.json_path}")
        logger.info(f"📦 Vector DB: {self.vector_db_path}")
        logger.info(f"🔗 Graph DB: Neo4j")
        logger.info("=" * 80)

        start_time = datetime.now()

        # Ingest to Vector DB
        vector_stats = self.ingest_to_vector_db()

        # Ingest to Graph DB
        graph_stats = self.ingest_to_graph_db()

        duration = (datetime.now() - start_time).total_seconds()

        # Final summary
        logger.info("\n" + "=" * 80)
        logger.info("✅ FULL INGESTION COMPLETE")
        logger.info("=" * 80)
        logger.info(f"⏱️  Duration: {duration:.2f}s")
        logger.info("\n📦 Vector DB (ChromaDB):")
        logger.info(f"  Patterns: {vector_stats['patterns_stored']}")
        logger.info(f"  Selectors: {vector_stats['selectors_stored']}")
        logger.info(f"  Relationships: {vector_stats['relationships_stored']}")
        logger.info("\n🔗 Graph DB (Neo4j):")
        logger.info(f"  Pattern nodes: {graph_stats.get('pattern_nodes_created', 0)}")
        logger.info(f"  File nodes: {graph_stats.get('file_nodes_created', 0)}")
        logger.info(f"  Selector nodes: {graph_stats.get('selector_nodes_created', 0)}")
        logger.info(f"  Relationship edges: {graph_stats.get('relationship_edges_created', 0)}")
        logger.info(f"  Cross-file edges: {graph_stats.get('cross_file_edges_created', 0)}")
        logger.info("\n❌ Total errors: {len(vector_stats['errors']) + len(graph_stats.get('errors', []))}")
        logger.info("=" * 80)

        return {
            "duration_seconds": duration,
            "vector_db_stats": vector_stats,
            "graph_db_stats": graph_stats,
            "metadata": self.data.get("metadata", {})
        }


if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(
        description='JSON to Database Ingestion System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full ingestion
  python json_to_db_ingester.py --input patterns_and_relationships.json

  # Custom paths
  python json_to_db_ingester.py --input patterns.json --vector-db ./my_vector_db

  # Neo4j credentials
  python json_to_db_ingester.py --input patterns.json --neo4j-uri bolt://localhost:7687 --neo4j-password mypassword
        """
    )

    parser.add_argument('--input', type=str, required=True, help='Input JSON file path')
    parser.add_argument('--vector-db', type=str, default='./vector_db', help='Vector DB path')
    parser.add_argument('--neo4j-uri', type=str, default='bolt://localhost:7687', help='Neo4j URI')
    parser.add_argument('--neo4j-user', type=str, default='neo4j', help='Neo4j username')
    parser.add_argument('--neo4j-password', type=str, default='password', help='Neo4j password')

    args = parser.parse_args()

    try:
        ingestor = JSONToDBIngestionSystem(
            json_path=args.input,
            vector_db_path=args.vector_db,
            neo4j_uri=args.neo4j_uri,
            neo4j_user=args.neo4j_user,
            neo4j_password=args.neo4j_password
        )

        results = ingestor.run_full_ingestion()

        print(f"\n✅ Ingestion completed successfully!")
        print(f"📊 Results: {json.dumps(results, indent=2)}")

    except Exception as e:
        logger.error(f"❌ Fatal error: {e}", exc_info=True)
        print(f"\n❌ Ingestion failed: {e}")
        exit(1)