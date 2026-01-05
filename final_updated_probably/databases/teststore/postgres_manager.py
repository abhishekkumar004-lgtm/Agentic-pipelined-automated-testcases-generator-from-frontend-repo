"""
PostgreSQL TestStore Database Manager
Handles test case storage, execution results, versioning, and feedback tracking
"""

import psycopg2
from psycopg2.extras import RealDictCursor, Json
import psycopg2.pool
from typing import Dict, List, Any, Optional, Tuple
import logging
import json
import uuid
from datetime import datetime, timezone
from dataclasses import dataclass
import os


@dataclass
class TestCase:
    """Test case data structure"""
    name: str
    module_name: str
    test_script: str
    test_flow: List[str]
    selectors_used: List[str]
    generation_mode: str  # 'fresh' or 'pr_based'
    pr_number: Optional[int] = None
    metadata: Optional[Dict] = None


@dataclass
class TestResult:
    """Test execution result"""
    test_case_id: str
    execution_id: str
    status: str  # 'passed', 'failed', 'skipped', 'error'
    duration_ms: int
    error_message: Optional[str] = None
    screenshots: Optional[List[str]] = None
    logs: Optional[str] = None


class PostgresTestStore:
    """
    PostgreSQL database for test intelligence system
    Manages:
    - Test case storage and versioning
    - Test execution results and history
    - Selector reliability tracking
    - Feedback and learning data
    - PR to test mappings
    """

    def __init__(self,
                 host: str = "localhost",
                 port: int = 5432,
                 database: str = "test_intelligence",
                 username: str = "postgres",
                 password: str = "password",
                 pool_size: int = 10):
        """Initialize PostgreSQL connection pool"""

        # Get credentials from environment if available
        self.host = os.getenv("POSTGRES_HOST", host)
        self.port = int(os.getenv("POSTGRES_PORT", port))
        self.database = os.getenv("POSTGRES_DB", database)
        self.username = os.getenv("POSTGRES_USER", username)
        self.password = os.getenv("POSTGRES_PASSWORD", password)

        try:
            # Create connection pool
            self.pool = psycopg2.pool.ThreadedConnectionPool(
                minconn=1,
                maxconn=pool_size,
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.username,
                password=self.password
            )

            # Initialize database schema
            self._create_tables()
            logging.info("PostgreSQL TestStore initialized successfully")

        except Exception as e:
            logging.error(f"Failed to initialize PostgreSQL: {e}")
            raise

    def _get_connection(self):
        """Get connection from pool"""
        return self.pool.getconn()

    def _return_connection(self, conn):
        """Return connection to pool"""
        self.pool.putconn(conn)

    def _create_tables(self):
        """Create all required tables"""
        conn = self._get_connection()
        try:
            with conn.cursor() as cursor:
                # Enable UUID extension
                cursor.execute("CREATE EXTENSION IF NOT EXISTS \"uuid-ossp\";")

                # Test cases table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS test_cases (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        name VARCHAR(255) NOT NULL,
                        module_name VARCHAR(255) NOT NULL,
                        test_script TEXT NOT NULL,
                        test_flow JSONB NOT NULL,
                        selectors_used JSONB NOT NULL,
                        generation_mode VARCHAR(50) NOT NULL,
                        pr_number INTEGER,
                        version INTEGER DEFAULT 1,
                        is_active BOOLEAN DEFAULT true,
                        metadata JSONB DEFAULT '{}',
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                        updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

                        UNIQUE(name, version)
                    );
                """)

                # Test versions table (tracks changes over time)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS test_versions (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        test_case_id UUID REFERENCES test_cases(id) ON DELETE CASCADE,
                        version INTEGER NOT NULL,
                        pr_number INTEGER,
                        change_type VARCHAR(50) NOT NULL, -- 'generated', 'updated', 'repaired', 'migrated'
                        original_xpath TEXT,
                        updated_xpath TEXT,
                        confidence_score FLOAT DEFAULT 1.0,
                        change_reason TEXT,
                        metadata JSONB DEFAULT '{}',
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

                        UNIQUE(test_case_id, version)
                    );
                """)

                # Test executions table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS test_executions (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        test_case_id UUID REFERENCES test_cases(id) ON DELETE CASCADE,
                        execution_id VARCHAR(255) NOT NULL,
                        status VARCHAR(50) NOT NULL, -- 'passed', 'failed', 'skipped', 'error'
                        duration_ms INTEGER NOT NULL,
                        error_message TEXT,
                        stack_trace TEXT,
                        screenshots JSONB DEFAULT '[]',
                        logs TEXT,
                        environment VARCHAR(100),
                        browser VARCHAR(50),
                        metadata JSONB DEFAULT '{}',
                        executed_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                    );
                """)

                # Selector reliability tracking
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS selector_reliability (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        selector TEXT NOT NULL,
                        component_name VARCHAR(255),
                        element_label VARCHAR(255),
                        success_count INTEGER DEFAULT 0,
                        failure_count INTEGER DEFAULT 0,
                        reliability_score FLOAT DEFAULT 1.0,
                        last_success_at TIMESTAMP WITH TIME ZONE,
                        last_failure_at TIMESTAMP WITH TIME ZONE,
                        failure_reasons JSONB DEFAULT '[]',
                        metadata JSONB DEFAULT '{}',
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                        updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

                        UNIQUE(selector, component_name)
                    );
                """)

                # Feedback tracking
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS feedback (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        feedback_type VARCHAR(100) NOT NULL, -- 'qa_feedback', 'test_failure', 'selector_broken', 'navigation_issue'
                        test_case_id UUID REFERENCES test_cases(id) ON DELETE SET NULL,
                        component_name VARCHAR(255),
                        selector TEXT,
                        content TEXT NOT NULL,
                        suggested_fix TEXT,
                        priority VARCHAR(20) DEFAULT 'medium', -- 'low', 'medium', 'high'
                        status VARCHAR(50) DEFAULT 'open', -- 'open', 'in_progress', 'resolved', 'ignored'
                        resolution_notes TEXT,
                        metadata JSONB DEFAULT '{}',
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                        resolved_at TIMESTAMP WITH TIME ZONE
                    );
                """)

                # PR mappings table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS pr_test_mappings (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        pr_number INTEGER NOT NULL,
                        test_case_id UUID REFERENCES test_cases(id) ON DELETE CASCADE,
                        mapping_type VARCHAR(50) NOT NULL, -- 'created', 'updated', 'affected'
                        confidence_score FLOAT DEFAULT 1.0,
                        analysis_data JSONB DEFAULT '{}',
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

                        UNIQUE(pr_number, test_case_id, mapping_type)
                    );
                """)

                # Test coverage tracking
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS test_coverage (
                        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                        module_name VARCHAR(255) NOT NULL,
                        component_name VARCHAR(255) NOT NULL,
                        coverage_type VARCHAR(50) NOT NULL, -- 'component', 'flow', 'integration'
                        test_case_id UUID REFERENCES test_cases(id) ON DELETE CASCADE,
                        coverage_percentage FLOAT DEFAULT 0.0,
                        missing_scenarios JSONB DEFAULT '[]',
                        metadata JSONB DEFAULT '{}',
                        calculated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

                        UNIQUE(module_name, component_name, coverage_type, test_case_id)
                    );
                """)

                # Create indexes
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_executions_test_case_id ON test_executions(test_case_id);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_executions_status ON test_executions(status);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_executions_executed_at ON test_executions(executed_at);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_feedback_type ON feedback(feedback_type);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_feedback_status ON feedback(status);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_feedback_component ON feedback(component_name);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_pr_mappings_pr_number ON pr_test_mappings(pr_number);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_coverage_module ON test_coverage(module_name);")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_coverage_component ON test_coverage(component_name);")

                conn.commit()

        except Exception as e:
            conn.rollback()
            logging.error(f"Error creating tables: {e}")
            raise
        finally:
            self._return_connection(conn)

    def store_test_case(self, test_case: TestCase) -> str:
        """
        Store a new test case

        Args:
            test_case: Test case to store

        Returns:
            Test case ID
        """
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                # Check if test already exists
                cursor.execute("""
                    SELECT id, version FROM test_cases
                    WHERE name = %s AND is_active = true
                    ORDER BY version DESC LIMIT 1
                """, (test_case.name,))

                existing = cursor.fetchone()
                version = existing['version'] + 1 if existing else 1

                # Insert new version
                cursor.execute("""
                    INSERT INTO test_cases (
                        name, module_name, test_script, test_flow, selectors_used,
                        generation_mode, pr_number, version, metadata
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s
                    ) RETURNING id
                """, (
                    test_case.name,
                    test_case.module_name,
                    test_case.test_script,
                    Json(test_case.test_flow),
                    Json(test_case.selectors_used),
                    test_case.generation_mode,
                    test_case.pr_number,
                    version,
                    Json(test_case.metadata or {})
                ))

                test_id = cursor.fetchone()['id']

                # Mark previous versions as inactive if this is a new version
                if existing:
                    cursor.execute("""
                        UPDATE test_cases SET is_active = false
                        WHERE name = %s AND id != %s
                    """, (test_case.name, test_id))

                conn.commit()
                return str(test_id)

        except Exception as e:
            conn.rollback()
            logging.error(f"Error storing test case: {e}")
            raise
        finally:
            self._return_connection(conn)

    def store_test_version(self, test_case_id: str, version: int, pr_number: Optional[int],
                          change_type: str, original_xpath: Optional[str] = None,
                          updated_xpath: Optional[str] = None, confidence_score: float = 1.0,
                          change_reason: Optional[str] = None, metadata: Optional[Dict] = None) -> str:
        """Store test version change information"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    INSERT INTO test_versions (
                        test_case_id, version, pr_number, change_type,
                        original_xpath, updated_xpath, confidence_score,
                        change_reason, metadata
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s
                    ) RETURNING id
                """, (
                    test_case_id, version, pr_number, change_type,
                    original_xpath, updated_xpath, confidence_score,
                    change_reason, Json(metadata or {})
                ))

                version_id = cursor.fetchone()['id']
                conn.commit()
                return str(version_id)

        except Exception as e:
            conn.rollback()
            logging.error(f"Error storing test version: {e}")
            raise
        finally:
            self._return_connection(conn)

    def store_test_execution(self, test_result: TestResult) -> str:
        """
        Store test execution result

        Args:
            test_result: Test execution result

        Returns:
            Execution record ID
        """
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    INSERT INTO test_executions (
                        test_case_id, execution_id, status, duration_ms,
                        error_message, screenshots, logs
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s
                    ) RETURNING id
                """, (
                    test_result.test_case_id,
                    test_result.execution_id,
                    test_result.status,
                    test_result.duration_ms,
                    test_result.error_message,
                    Json(test_result.screenshots or []),
                    test_result.logs
                ))

                execution_id = cursor.fetchone()['id']
                conn.commit()

                # Update selector reliability if test failed due to selector issues
                if test_result.status == 'failed' and 'selector' in (test_result.error_message or '').lower():
                    self._update_selector_reliability_on_failure(test_result.test_case_id, test_result.error_message)

                return str(execution_id)

        except Exception as e:
            conn.rollback()
            logging.error(f"Error storing test execution: {e}")
            raise
        finally:
            self._return_connection(conn)

    def update_selector_reliability(self, selector: str, component_name: str,
                                  success: bool, failure_reason: Optional[str] = None) -> bool:
        """Update selector reliability tracking"""
        conn = self._get_connection()
        try:
            with conn.cursor() as cursor:
                # Get current reliability data
                cursor.execute("""
                    SELECT success_count, failure_count FROM selector_reliability
                    WHERE selector = %s AND component_name = %s
                """, (selector, component_name))

                existing = cursor.fetchone()

                if existing:
                    success_count, failure_count = existing
                    if success:
                        success_count += 1
                    else:
                        failure_count += 1

                    reliability_score = success_count / (success_count + failure_count)

                    # Update existing record
                    cursor.execute("""
                        UPDATE selector_reliability SET
                            success_count = %s,
                            failure_count = %s,
                            reliability_score = %s,
                            last_success_at = CASE WHEN %s THEN NOW() ELSE last_success_at END,
                            last_failure_at = CASE WHEN NOT %s THEN NOW() ELSE last_failure_at END,
                            failure_reasons = CASE
                                WHEN NOT %s AND %s IS NOT NULL THEN
                                    failure_reasons || %s::jsonb
                                ELSE failure_reasons
                            END,
                            updated_at = NOW()
                        WHERE selector = %s AND component_name = %s
                    """, (
                        success_count, failure_count, reliability_score,
                        success, success, success, failure_reason,
                        Json([failure_reason]) if failure_reason else Json([]),
                        selector, component_name
                    ))
                else:
                    # Create new record
                    cursor.execute("""
                        INSERT INTO selector_reliability (
                            selector, component_name, success_count, failure_count,
                            reliability_score, last_success_at, last_failure_at, failure_reasons
                        ) VALUES (
                            %s, %s, %s, %s, %s,
                            CASE WHEN %s THEN NOW() ELSE NULL END,
                            CASE WHEN NOT %s THEN NOW() ELSE NULL END,
                            %s
                        )
                    """, (
                        selector, component_name,
                        1 if success else 0,
                        0 if success else 1,
                        1.0 if success else 0.0,
                        success, success,
                        Json([failure_reason] if failure_reason and not success else [])
                    ))

                conn.commit()
                return True

        except Exception as e:
            conn.rollback()
            logging.error(f"Error updating selector reliability: {e}")
            return False
        finally:
            self._return_connection(conn)

    def store_feedback(self, feedback_type: str, content: str,
                      test_case_id: Optional[str] = None, component_name: Optional[str] = None,
                      selector: Optional[str] = None, suggested_fix: Optional[str] = None,
                      priority: str = 'medium', metadata: Optional[Dict] = None) -> str:
        """Store feedback for learning"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    INSERT INTO feedback (
                        feedback_type, test_case_id, component_name, selector,
                        content, suggested_fix, priority, metadata
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s
                    ) RETURNING id
                """, (
                    feedback_type, test_case_id, component_name, selector,
                    content, suggested_fix, priority, Json(metadata or {})
                ))

                feedback_id = cursor.fetchone()['id']
                conn.commit()
                return str(feedback_id)

        except Exception as e:
            conn.rollback()
            logging.error(f"Error storing feedback: {e}")
            raise
        finally:
            self._return_connection(conn)

    def get_tests_by_module(self, module_name: str, active_only: bool = True) -> List[Dict[str, Any]]:
        """Get all tests for a module"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                query = """
                    SELECT * FROM test_cases
                    WHERE module_name = %s
                """
                params = [module_name]

                if active_only:
                    query += " AND is_active = true"

                query += " ORDER BY created_at DESC"

                cursor.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            logging.error(f"Error getting tests by module: {e}")
            return []
        finally:
            self._return_connection(conn)

    def get_tests_affected_by_pr(self, pr_number: int) -> List[Dict[str, Any]]:
        """Get tests affected by a PR"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    SELECT tc.*, ptm.mapping_type, ptm.confidence_score
                    FROM test_cases tc
                    JOIN pr_test_mappings ptm ON tc.id = ptm.test_case_id
                    WHERE ptm.pr_number = %s AND tc.is_active = true
                    ORDER BY ptm.mapping_type, tc.name
                """, (pr_number,))

                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            logging.error(f"Error getting tests by PR: {e}")
            return []
        finally:
            self._return_connection(conn)

    def get_test_execution_history(self, test_case_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get execution history for a test"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    SELECT * FROM test_executions
                    WHERE test_case_id = %s
                    ORDER BY executed_at DESC
                    LIMIT %s
                """, (test_case_id, limit))

                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            logging.error(f"Error getting execution history: {e}")
            return []
        finally:
            self._return_connection(conn)

    def get_unreliable_selectors(self, threshold: float = 0.8) -> List[Dict[str, Any]]:
        """Get selectors with low reliability scores"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute("""
                    SELECT * FROM selector_reliability
                    WHERE reliability_score < %s
                    ORDER BY reliability_score ASC, failure_count DESC
                """, (threshold,))

                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            logging.error(f"Error getting unreliable selectors: {e}")
            return []
        finally:
            self._return_connection(conn)

    def get_open_feedback(self, feedback_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get open feedback items"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                query = "SELECT * FROM feedback WHERE status = 'open'"
                params = []

                if feedback_type:
                    query += " AND feedback_type = %s"
                    params.append(feedback_type)

                query += " ORDER BY priority DESC, created_at ASC"

                cursor.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]

        except Exception as e:
            logging.error(f"Error getting open feedback: {e}")
            return []
        finally:
            self._return_connection(conn)

    def _update_selector_reliability_on_failure(self, test_case_id: str, error_message: Optional[str]):
        """Update selector reliability when test fails due to selector issues"""
        if not error_message:
            return

        # Extract selector from error message (simple heuristic)
        # This would need to be more sophisticated in practice
        import re
        xpath_pattern = r'//[^\s"\']+|xpath[:\s]*["\']([^"\']+)["\']'
        css_pattern = r'css[:\s]*["\']([^"\']+)["\']'

        selectors = []
        selectors.extend(re.findall(xpath_pattern, error_message))
        selectors.extend(re.findall(css_pattern, error_message))

        for selector in selectors[:3]:  # Limit to first 3 found selectors
            if selector and len(selector) > 5:
                self.update_selector_reliability(selector, "unknown", False, error_message[:200])

    def health_check(self) -> Dict[str, Any]:
        """Check database health and return statistics"""
        conn = self._get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                stats = {}

                # Table counts
                tables = ['test_cases', 'test_executions', 'selector_reliability', 'feedback', 'pr_test_mappings']
                for table in tables:
                    cursor.execute(f"SELECT COUNT(*) as count FROM {table}")
                    stats[table] = cursor.fetchone()['count']

                # Recent activity
                cursor.execute("""
                    SELECT COUNT(*) as recent_executions FROM test_executions
                    WHERE executed_at > NOW() - INTERVAL '24 hours'
                """)
                stats['recent_executions'] = cursor.fetchone()['recent_executions']

                cursor.execute("""
                    SELECT COUNT(*) as failed_tests FROM test_executions
                    WHERE status = 'failed' AND executed_at > NOW() - INTERVAL '24 hours'
                """)
                stats['recent_failures'] = cursor.fetchone()['failed_tests']

                stats['status'] = 'healthy'
                return stats

        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
        finally:
            self._return_connection(conn)

    def close(self):
        """Close all connections"""
        if self.pool:
            self.pool.closeall()