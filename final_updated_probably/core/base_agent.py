#!/usr/bin/env python3
"""
Base Agent Framework for Test Intelligence Platform
Provides common functionality for all 15 agents in the system
"""

import logging
import uuid
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass, asdict
from enum import Enum

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AgentStatus(Enum):
    """Agent execution status"""
    IDLE = "idle"
    RUNNING = "running"
    COMPLETED = "completed"
    ERROR = "error"
    PAUSED = "paused"


class MessageType(Enum):
    """Inter-agent message types"""
    REQUEST = "request"
    RESPONSE = "response"
    NOTIFICATION = "notification"
    ERROR = "error"
    HEARTBEAT = "heartbeat"


@dataclass
class AgentMessage:
    """Standard message format for inter-agent communication"""
    id: str
    sender_id: str
    receiver_id: str
    message_type: MessageType
    content: Dict[str, Any]
    timestamp: str
    correlation_id: Optional[str] = None
    priority: int = 5  # 1-10, 1 being highest priority

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AgentMessage':
        """Create from dictionary"""
        data['message_type'] = MessageType(data['message_type'])
        return cls(**data)


@dataclass
class AgentCapability:
    """Defines what an agent can do"""
    name: str
    description: str
    input_schema: Dict[str, Any]
    output_schema: Dict[str, Any]
    dependencies: List[str] = None
    estimated_duration: Optional[int] = None  # in seconds


@dataclass
class AgentMetrics:
    """Agent performance metrics"""
    executions_count: int = 0
    success_rate: float = 0.0
    average_duration: float = 0.0
    total_errors: int = 0
    last_execution: Optional[str] = None
    uptime_percentage: float = 100.0


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the Test Intelligence Platform

    Provides:
    - Standard interface for agent communication
    - Common lifecycle management
    - Metrics collection
    - Error handling
    - Message routing
    """

    def __init__(self, agent_id: str, agent_name: str, capabilities: List[AgentCapability] = None):
        """Initialize base agent"""
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.capabilities = capabilities or []
        self.status = AgentStatus.IDLE
        self.metrics = AgentMetrics()

        # Message handling
        self.inbox: List[AgentMessage] = []
        self.outbox: List[AgentMessage] = []

        # Agent registry for communication
        self.agent_registry: Dict[str, 'BaseAgent'] = {}

        # Execution context
        self.current_task_id: Optional[str] = None
        self.execution_start_time: Optional[datetime] = None

        logger.info(f"🤖 Agent {self.agent_name} ({self.agent_id}) initialized")

    @abstractmethod
    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """
        Process incoming message and optionally return response

        Args:
            message: Incoming message to process

        Returns:
            Optional response message
        """
        pass

    @abstractmethod
    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self.capabilities

    def send_message(self, receiver_id: str, message_type: MessageType,
                    content: Dict[str, Any], correlation_id: Optional[str] = None) -> str:
        """
        Send message to another agent

        Args:
            receiver_id: Target agent ID
            message_type: Type of message
            content: Message content
            correlation_id: Optional correlation ID for tracking

        Returns:
            Message ID
        """
        message = AgentMessage(
            id=str(uuid.uuid4()),
            sender_id=self.agent_id,
            receiver_id=receiver_id,
            message_type=message_type,
            content=content,
            timestamp=datetime.now().isoformat(),
            correlation_id=correlation_id
        )

        self.outbox.append(message)

        # Route message if registry is available
        if receiver_id in self.agent_registry:
            self.agent_registry[receiver_id].receive_message(message)

        logger.debug(f"📤 {self.agent_name} sent {message_type.value} to {receiver_id}")
        return message.id

    def receive_message(self, message: AgentMessage) -> None:
        """
        Receive message from another agent

        Args:
            message: Incoming message
        """
        self.inbox.append(message)
        logger.debug(f"📥 {self.agent_name} received {message.message_type.value} from {message.sender_id}")

    def process_inbox(self) -> List[AgentMessage]:
        """
        Process all messages in inbox

        Returns:
            List of response messages
        """
        responses = []

        while self.inbox:
            message = self.inbox.pop(0)
            try:
                response = self.process_message(message)
                if response:
                    responses.append(response)
            except Exception as e:
                logger.error(f"❌ {self.agent_name} error processing message: {e}")
                # Send error response
                error_response = AgentMessage(
                    id=str(uuid.uuid4()),
                    sender_id=self.agent_id,
                    receiver_id=message.sender_id,
                    message_type=MessageType.ERROR,
                    content={"error": str(e), "original_message_id": message.id},
                    timestamp=datetime.now().isoformat(),
                    correlation_id=message.correlation_id
                )
                responses.append(error_response)

        return responses

    def start_task(self, task_id: str) -> None:
        """Start a new task execution"""
        self.current_task_id = task_id
        self.execution_start_time = datetime.now()
        self.status = AgentStatus.RUNNING
        logger.info(f"🎯 {self.agent_name} started task: {task_id}")

    def complete_task(self, success: bool = True) -> None:
        """Complete current task and update metrics"""
        if self.execution_start_time:
            duration = (datetime.now() - self.execution_start_time).total_seconds()
            self.update_metrics(success, duration)

        self.status = AgentStatus.COMPLETED if success else AgentStatus.ERROR
        self.current_task_id = None
        self.execution_start_time = None

        status_emoji = "✅" if success else "❌"
        logger.info(f"{status_emoji} {self.agent_name} completed task")

    def update_metrics(self, success: bool, duration: float) -> None:
        """Update agent performance metrics"""
        self.metrics.executions_count += 1
        self.metrics.last_execution = datetime.now().isoformat()

        if success:
            # Update success rate
            total_successes = (self.metrics.success_rate * (self.metrics.executions_count - 1) / 100) + 1
            self.metrics.success_rate = (total_successes / self.metrics.executions_count) * 100
        else:
            self.metrics.total_errors += 1
            # Update success rate
            total_successes = self.metrics.success_rate * (self.metrics.executions_count - 1) / 100
            self.metrics.success_rate = (total_successes / self.metrics.executions_count) * 100

        # Update average duration
        total_duration = self.metrics.average_duration * (self.metrics.executions_count - 1) + duration
        self.metrics.average_duration = total_duration / self.metrics.executions_count

    def register_with_orchestrator(self, agent_registry: Dict[str, 'BaseAgent']) -> None:
        """Register with the agent orchestrator"""
        self.agent_registry = agent_registry
        logger.info(f"🔗 {self.agent_name} registered with orchestrator")

    def health_check(self) -> Dict[str, Any]:
        """Return agent health status"""
        return {
            "agent_id": self.agent_id,
            "agent_name": self.agent_name,
            "status": self.status.value,
            "inbox_size": len(self.inbox),
            "outbox_size": len(self.outbox),
            "current_task": self.current_task_id,
            "metrics": asdict(self.metrics),
            "capabilities_count": len(self.capabilities),
            "uptime": self.metrics.uptime_percentage
        }

    def get_status_summary(self) -> str:
        """Get human-readable status summary"""
        status_emoji = {
            AgentStatus.IDLE: "💤",
            AgentStatus.RUNNING: "🏃",
            AgentStatus.COMPLETED: "✅",
            AgentStatus.ERROR: "❌",
            AgentStatus.PAUSED: "⏸️"
        }

        return f"{status_emoji.get(self.status, '❓')} {self.agent_name} | " \
               f"Executions: {self.metrics.executions_count} | " \
               f"Success: {self.metrics.success_rate:.1f}% | " \
               f"Avg Duration: {self.metrics.average_duration:.2f}s"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.agent_id}, name={self.agent_name}, status={self.status.value})"


class AgentLayer(Enum):
    """Agent layer classification for the 15-agent architecture"""
    INGESTION = "ingestion"
    KNOWLEDGE_STORE = "knowledge_store"
    TEST_GENERATION = "test_generation"
    INTELLIGENCE = "intelligence"
    EXECUTION_FEEDBACK = "execution_feedback"


@dataclass
class AgentConfig:
    """Configuration for agent initialization"""
    layer: AgentLayer
    dependencies: List[str] = None
    max_concurrent_tasks: int = 1
    timeout_seconds: int = 300
    retry_attempts: int = 3
    priority: int = 5


class LayeredAgent(BaseAgent):
    """
    Extended base agent with layer-specific functionality
    Used by all agents in the 15-agent architecture
    """

    def __init__(self, agent_id: str, agent_name: str, config: AgentConfig,
                 capabilities: List[AgentCapability] = None):
        super().__init__(agent_id, agent_name, capabilities)
        self.config = config
        self.layer = config.layer
        self.dependencies = config.dependencies or []
        self.concurrent_tasks = 0
        self.max_concurrent_tasks = config.max_concurrent_tasks

    def can_accept_task(self) -> bool:
        """Check if agent can accept new task"""
        return (self.status in [AgentStatus.IDLE, AgentStatus.COMPLETED] and
                self.concurrent_tasks < self.max_concurrent_tasks)

    def start_task(self, task_id: str) -> None:
        """Start task with concurrency control"""
        if not self.can_accept_task():
            raise ValueError(f"Agent {self.agent_name} cannot accept new task")

        self.concurrent_tasks += 1
        super().start_task(task_id)

    def complete_task(self, success: bool = True) -> None:
        """Complete task and update concurrency"""
        self.concurrent_tasks = max(0, self.concurrent_tasks - 1)
        super().complete_task(success)

    def get_layer_info(self) -> Dict[str, Any]:
        """Get layer-specific information"""
        return {
            "layer": self.layer.value,
            "dependencies": self.dependencies,
            "concurrent_tasks": self.concurrent_tasks,
            "max_concurrent_tasks": self.max_concurrent_tasks,
            "can_accept_task": self.can_accept_task()
        }