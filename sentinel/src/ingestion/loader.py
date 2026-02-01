from abc import ABC, abstractmethod
from typing import List
from .models import Message

class BaseLoader(ABC):
    @abstractmethod
    def load(self) -> List[Message]:
        pass
