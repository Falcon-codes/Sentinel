import random
import uuid
from datetime import datetime, timedelta
from faker import Faker
from .models import Message

fake = Faker()

class MockGenerator:
    def __init__(self):
        self.sources = ['whatsapp', 'email', 'review']
        self.sentiments = ['positive', 'neutral', 'negative', 'angry']
        
        # Keywords to simulate Nigerian context and specific intents
        self.slang_templates = [
            "Abeg help me check my order {order_id}",
            "Wetin de happen with my subscription?",
            "I don taya for this service o.",
            "Una do well, the product sweet die.",
            "My app just de crash anyhow, fix am abeg.",
            "I want to upgrade my plan, how I go do am?",
            "This is the worst experience ever. I de cancel.",
            "Thank you very much, excellent service.",
            "Why my account balance never update?",
            "Process my refund or I go report una."
        ]

    def generate_message(self, source=None) -> Message:
        if not source:
            source = random.choice(self.sources)
            
        content = random.choice(self.slang_templates).format(order_id=fake.bothify(text='##??##'))
        
        # Mix in some standard Faker text occasionally
        if random.random() > 0.7:
            content = fake.sentence()

        return Message(
            id=str(uuid.uuid4()),
            source=source,
            content=content,
            timestamp=datetime.now() - timedelta(minutes=random.randint(1, 1000)),
            sender_id=fake.user_name(),
            metadata={'platform_version': '1.0', 'device': 'mobile'}
        )

    def generate_batch(self, count=10) -> list[Message]:
        return [self.generate_message() for _ in range(count)]
