#!/usr/bin/env python3
"""
Database Initialization Script
Sets up all three databases (Vector, Graph, TestStore) with proper schemas and connections
"""

import os
import sys
import logging
import json
import subprocess
from pathlib import Path
from typing import Dict, Any

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from databases.db_manager import DatabaseManager
from core.config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


class DatabaseInitializer:
    """Initialize and verify all databases"""

    def __init__(self, config: Config):
        self.config = config
        self.db_config = self._load_db_config()

    def _load_db_config(self) -> Dict[str, Any]:
        """Load database configuration"""
        return {
            "vector_db": {
                "persist_directory": str(self.config.CACHE_DIR / "chroma_data")
            },
            "graph_db": {
                "uri": os.getenv("NEO4J_URI", "bolt://localhost:7687"),
                "username": os.getenv("NEO4J_USERNAME", "neo4j"),
                "password": os.getenv("NEO4J_PASSWORD", "password")
            },
            "teststore_db": {
                "host": os.getenv("POSTGRES_HOST", "localhost"),
                "port": int(os.getenv("POSTGRES_PORT", 5432)),
                "database": os.getenv("POSTGRES_DB", "test_intelligence"),
                "username": os.getenv("POSTGRES_USER", "postgres"),
                "password": os.getenv("POSTGRES_PASSWORD", "password")
            }
        }

    def check_dependencies(self) -> bool:
        """Check if all required dependencies are installed"""
        logger.info("🔧 Checking dependencies...")

        required_packages = [
            "chromadb",
            "neo4j",
            "psycopg2"
        ]

        missing_packages = []

        for package in required_packages:
            try:
                __import__(package.replace("-", "_"))
                logger.info(f"✅ {package} is installed")
            except ImportError:
                logger.error(f"❌ {package} is missing")
                missing_packages.append(package)

        if missing_packages:
            logger.error(f"Missing packages: {', '.join(missing_packages)}")
            logger.info("Install with: pip install " + " ".join(missing_packages))
            return False

        return True

    def check_external_services(self) -> Dict[str, bool]:
        """Check if external database services are running"""
        logger.info("🔍 Checking external database services...")

        services_status = {}

        # Check Neo4j
        try:
            from neo4j import GraphDatabase
            driver = GraphDatabase.driver(
                self.db_config["graph_db"]["uri"],
                auth=(
                    self.db_config["graph_db"]["username"],
                    self.db_config["graph_db"]["password"]
                )
            )
            with driver.session() as session:
                session.run("RETURN 1")
            driver.close()
            logger.info("✅ Neo4j is accessible")
            services_status["neo4j"] = True
        except Exception as e:
            logger.error(f"❌ Neo4j connection failed: {e}")
            services_status["neo4j"] = False

        # Check PostgreSQL
        try:
            import psycopg2
            conn = psycopg2.connect(
                host=self.db_config["teststore_db"]["host"],
                port=self.db_config["teststore_db"]["port"],
                database=self.db_config["teststore_db"]["database"],
                user=self.db_config["teststore_db"]["username"],
                password=self.db_config["teststore_db"]["password"]
            )
            conn.close()
            logger.info("✅ PostgreSQL is accessible")
            services_status["postgresql"] = True
        except Exception as e:
            logger.error(f"❌ PostgreSQL connection failed: {e}")
            services_status["postgresql"] = False

        return services_status

    def create_postgres_database(self) -> bool:
        """Create PostgreSQL database if it doesn't exist"""
        try:
            import psycopg2
            from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

            # Connect to default postgres database
            conn = psycopg2.connect(
                host=self.db_config["teststore_db"]["host"],
                port=self.db_config["teststore_db"]["port"],
                database="postgres",
                user=self.db_config["teststore_db"]["username"],
                password=self.db_config["teststore_db"]["password"]
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

            with conn.cursor() as cursor:
                # Check if database exists
                cursor.execute(
                    "SELECT 1 FROM pg_database WHERE datname = %s",
                    (self.db_config["teststore_db"]["database"],)
                )

                if not cursor.fetchone():
                    # Create database
                    cursor.execute(f'CREATE DATABASE "{self.db_config["teststore_db"]["database"]}"')
                    logger.info(f"✅ Created PostgreSQL database: {self.db_config['teststore_db']['database']}")
                else:
                    logger.info(f"✅ PostgreSQL database already exists: {self.db_config['teststore_db']['database']}")

            conn.close()
            return True

        except Exception as e:
            logger.error(f"❌ Failed to create PostgreSQL database: {e}")
            return False

    def initialize_databases(self) -> bool:
        """Initialize all databases with proper schemas"""
        logger.info("🚀 Initializing databases...")

        try:
            # Create database manager (this will create all schemas)
            db_manager = DatabaseManager(self.db_config)

            # Test basic operations
            logger.info("🧪 Testing database operations...")

            # Test Vector DB
            health_check = db_manager.health_check()
            if health_check.get('vector_db', {}).get('status') == 'healthy':
                logger.info("✅ ChromaDB (Vector DB) initialized successfully")
            else:
                logger.error("❌ ChromaDB initialization failed")
                return False

            # Test Graph DB
            if health_check.get('graph_db', {}).get('status') == 'healthy':
                logger.info("✅ Neo4j (Graph DB) initialized successfully")
            else:
                logger.error("❌ Neo4j initialization failed")
                return False

            # Test TestStore DB
            if health_check.get('teststore_db', {}).get('status') == 'healthy':
                logger.info("✅ PostgreSQL (TestStore DB) initialized successfully")
            else:
                logger.error("❌ PostgreSQL initialization failed")
                return False

            # Clean up
            db_manager.close_all_connections()

            logger.info("🎉 All databases initialized successfully!")
            return True

        except Exception as e:
            logger.error(f"❌ Database initialization failed: {e}")
            return False

    def create_sample_data(self) -> bool:
        """Create sample data for testing"""
        logger.info("📋 Creating sample data...")

        try:
            db_manager = DatabaseManager(self.db_config)

            # Sample component data
            sample_component = {
                'component_name': 'LoginForm',
                'file_path': '/src/components/LoginForm.res',
                'component_code': '''
@react.component
let make = () => {
  <form className="login-form">
    <input type_="email" placeholder="Email" />
    <input type_="password" placeholder="Password" />
    <button type_="submit">Login</button>
  </form>
}
                ''',
                'component_type': 'form',
                'imports': ['React'],
                'props': {'onSubmit': 'function'},
                'dom_structure': {
                    'type': 'form',
                    'children': ['input[email]', 'input[password]', 'button[submit]']
                },
                'dom_elements': [
                    {
                        'label': 'email_input',
                        'type': 'input',
                        'selectors': ['input[type="email"]', '.email-input'],
                        'text': '',
                        'classes': ['form-input', 'email-input'],
                        'appears_after': ['form_loaded'],
                        'xpath_candidates': ['//input[@type="email"]', '//input[@placeholder="Email"]']
                    },
                    {
                        'label': 'password_input',
                        'type': 'input',
                        'selectors': ['input[type="password"]', '.password-input'],
                        'text': '',
                        'classes': ['form-input', 'password-input'],
                        'appears_after': ['form_loaded'],
                        'xpath_candidates': ['//input[@type="password"]', '//input[@placeholder="Password"]']
                    },
                    {
                        'label': 'login_button',
                        'type': 'button',
                        'selectors': ['button[type="submit"]', '.login-btn'],
                        'text': 'Login',
                        'classes': ['btn', 'login-btn'],
                        'appears_after': ['form_loaded', 'inputs_filled'],
                        'xpath_candidates': ['//button[@type="submit"]', '//button[text()="Login"]']
                    }
                ],
                'metadata': {'created_by': 'sample_data_generator'}
            }

            # Store sample component
            component_ids = db_manager.store_complete_component(**sample_component)
            logger.info(f"✅ Sample component stored: {component_ids}")

            # Sample test case
            sample_test = {
                'test_name': 'test_login_flow',
                'module_name': 'authentication',
                'test_script': '''
async function testLogin() {
    await page.goto('/login');
    await page.fill('input[type="email"]', 'test@example.com');
    await page.fill('input[type="password"]', 'password123');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL('/dashboard');
}
                ''',
                'test_flow': ['navigate_to_login', 'enter_email', 'enter_password', 'click_submit', 'verify_redirect'],
                'test_steps': [
                    {'action': 'navigate', 'target': '/login'},
                    {'action': 'fill', 'target': 'email_input', 'value': 'test@example.com'},
                    {'action': 'fill', 'target': 'password_input', 'value': 'password123'},
                    {'action': 'click', 'target': 'login_button'},
                    {'action': 'verify', 'target': 'url', 'expected': '/dashboard'}
                ],
                'selectors_used': ['input[type="email"]', 'input[type="password"]', 'button[type="submit"]'],
                'assertions': [
                    {'type': 'url_change', 'expected': '/dashboard'}
                ],
                'components_tested': ['LoginForm'],
                'generation_mode': 'fresh',
                'metadata': {'created_by': 'sample_data_generator'}
            }

            # Store sample test
            test_ids = db_manager.store_complete_test_case(**sample_test)
            logger.info(f"✅ Sample test case stored: {test_ids}")

            db_manager.close_all_connections()

            logger.info("🎉 Sample data created successfully!")
            return True

        except Exception as e:
            logger.error(f"❌ Sample data creation failed: {e}")
            return False

    def print_connection_info(self):
        """Print database connection information"""
        logger.info("📋 Database Connection Information:")
        logger.info(f"Vector DB (ChromaDB): {self.db_config['vector_db']['persist_directory']}")
        logger.info(f"Graph DB (Neo4j): {self.db_config['graph_db']['uri']}")
        logger.info(f"TestStore DB (PostgreSQL): {self.db_config['teststore_db']['host']}:{self.db_config['teststore_db']['port']}/{self.db_config['teststore_db']['database']}")

    def generate_docker_compose(self) -> bool:
        """Generate docker-compose.yml for external services"""
        docker_compose = {
            'version': '3.8',
            'services': {
                'neo4j': {
                    'image': 'neo4j:5.13',
                    'ports': ['7474:7474', '7687:7687'],
                    'environment': [
                        'NEO4J_AUTH=neo4j/password',
                        'NEO4J_PLUGINS=["apoc"]'
                    ],
                    'volumes': ['neo4j_data:/data']
                },
                'postgres': {
                    'image': 'postgres:15',
                    'ports': ['5432:5432'],
                    'environment': [
                        'POSTGRES_DB=test_intelligence',
                        'POSTGRES_USER=postgres',
                        'POSTGRES_PASSWORD=password'
                    ],
                    'volumes': ['postgres_data:/var/lib/postgresql/data']
                }
            },
            'volumes': {
                'neo4j_data': {},
                'postgres_data': {}
            }
        }

        try:
            import yaml
            with open('docker-compose.yml', 'w') as f:
                yaml.dump(docker_compose, f, default_flow_style=False)
            logger.info("✅ Generated docker-compose.yml")
            return True
        except ImportError:
            # Fallback to JSON-like format
            with open('docker-compose.yml', 'w') as f:
                f.write('''version: '3.8'

services:
  neo4j:
    image: neo4j:5.13
    ports:
      - "7474:7474"
      - "7687:7687"
    environment:
      - NEO4J_AUTH=neo4j/password
      - NEO4J_PLUGINS=["apoc"]
    volumes:
      - neo4j_data:/data

  postgres:
    image: postgres:15
    ports:
      - "5432:5432"
    environment:
      - POSTGRES_DB=test_intelligence
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  neo4j_data:
  postgres_data:
''')
            logger.info("✅ Generated docker-compose.yml (manual format)")
            return True


def main():
    """Main initialization function"""
    logger.info("🚀 Starting Test Intelligence Database Initialization")

    try:
        # Load configuration
        config = Config()

        # Initialize database initializer
        db_init = DatabaseInitializer(config)

        # Print connection info
        db_init.print_connection_info()

        # Step 1: Check dependencies
        if not db_init.check_dependencies():
            logger.error("❌ Dependencies check failed. Please install missing packages.")
            return False

        # Step 2: Generate docker-compose for services
        logger.info("📋 Generating docker-compose.yml for external services...")
        db_init.generate_docker_compose()

        # Step 3: Check services
        services_status = db_init.check_external_services()

        # Step 4: Create PostgreSQL database if needed
        if services_status.get("postgresql", False):
            db_init.create_postgres_database()

        # Step 5: Initialize all databases
        if all(services_status.values()):
            success = db_init.initialize_databases()
            if success:
                # Step 6: Create sample data
                db_init.create_sample_data()
                logger.info("🎉 Database initialization completed successfully!")
                logger.info("💡 You can now run the test intelligence system.")
                return True
            else:
                logger.error("❌ Database initialization failed.")
                return False
        else:
            logger.error("❌ Some database services are not accessible.")
            logger.info("💡 Run 'docker-compose up -d' to start Neo4j and PostgreSQL services.")
            return False

    except Exception as e:
        logger.error(f"❌ Initialization failed: {e}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)