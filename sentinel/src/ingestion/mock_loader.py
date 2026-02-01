from typing import List
from .loader import BaseLoader
from .models import Message
from .mock_generator import MockGenerator

class MockLoader(BaseLoader):
    def __init__(self, count=10):
        self.generator = MockGenerator()
        self.count = count

    def load(self) -> List[Message]:
        return self.generator.generate_batch(self.count)
