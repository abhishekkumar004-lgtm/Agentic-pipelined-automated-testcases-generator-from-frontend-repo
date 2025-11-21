"""
Base Agent class with common functionality for all agents
"""

from abc import ABC, abstractmethod
from typing import Any, Dict
import logging
import json
from pathlib import Path
from datetime import datetime


class BaseAgent(ABC):
    """Base class for all agents in the pipeline"""

    # Class-level execution counters for each agent type
    _execution_counters = {}

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize base agent

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.logger = logging.getLogger(self.__class__.__name__)

        # Initialize execution counter for this agent type
        agent_name = self.__class__.__name__
        if agent_name not in BaseAgent._execution_counters:
            BaseAgent._execution_counters[agent_name] = 0

        # Setup agent logs directory
        self.logs_dir = Path(config.get('output', {}).get('directory', './output')) / 'agent_logs'
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        self.setup()

    def setup(self):
        """Setup method called after initialization"""
        pass

    def _record_execution(self, input_data: Any, output_data: Any, execution_num: int):
        """
        Record agent execution input and output to files

        Args:
            input_data: Input data provided to agent
            output_data: Output data returned by agent
            execution_num: Execution number for this agent
        """
        agent_name = self.__class__.__name__
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Create filename with agent name and execution number
        filename = f"{agent_name}_{execution_num}_{timestamp}.json"
        filepath = self.logs_dir / filename

        # Prepare data to record
        record = {
            "agent": agent_name,
            "execution_number": execution_num,
            "timestamp": datetime.now().isoformat(),
            "input": self._serialize_data(input_data),
            "output": self._serialize_data(output_data)
        }

        # Write to file
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(record, f, indent=2, ensure_ascii=False)
            self.logger.info(f"📝 Recorded execution to: {filepath}")
        except Exception as e:
            self.logger.warning(f"Failed to record execution: {e}")

    def _serialize_data(self, data: Any) -> Any:
        """
        Serialize data for JSON storage

        Args:
            data: Data to serialize

        Returns:
            JSON-serializable version of data
        """
        if data is None:
            return None
        elif isinstance(data, (str, int, float, bool)):
            return data
        elif isinstance(data, dict):
            return {k: self._serialize_data(v) for k, v in data.items()}
        elif isinstance(data, (list, tuple)):
            return [self._serialize_data(item) for item in data]
        else:
            # For objects, try to convert to string
            return str(data)

    @abstractmethod
    def _execute_impl(self, input_data: Any) -> Any:
        """
        Execute the agent's main functionality (implementation)
        Subclasses should implement this instead of execute()

        Args:
            input_data: Input data for the agent

        Returns:
            Processed output data
        """
        pass

    def execute(self, input_data: Any = None) -> Any:
        """
        Execute the agent with input/output recording

        Args:
            input_data: Input data for the agent

        Returns:
            Processed output data
        """
        # Increment execution counter
        agent_name = self.__class__.__name__
        BaseAgent._execution_counters[agent_name] += 1
        execution_num = BaseAgent._execution_counters[agent_name]

        # Execute the agent implementation
        output_data = self._execute_impl(input_data)

        # Record input and output
        self._record_execution(input_data, output_data, execution_num)

        return output_data

    def validate_input(self, input_data: Any) -> bool:
        """
        Validate input data

        Args:
            input_data: Input data to validate

        Returns:
            True if valid, False otherwise
        """
        return True

    def log_progress(self, message: str, level: str = "info"):
        """
        Log progress message

        Args:
            message: Message to log
            level: Log level (info, warning, error)
        """
        if level == "info":
            self.logger.info(message)
        elif level == "warning":
            self.logger.warning(message)
        elif level == "error":
            self.logger.error(message)
