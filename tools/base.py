from abc import ABC, abstractmethod


class BaseTool(ABC):
    """
    Base interface for all tools.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique tool name."""
        pass

    @abstractmethod
    def execute(self, query: str):
        """Execute the tool."""
        pass