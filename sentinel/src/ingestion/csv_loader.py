import pandas as pd
from typing import List
from datetime import datetime
import uuid
from ..ingestion.models import Message
from ..ingestion.loader import BaseLoader

class ReviewCSVLoader(BaseLoader):
    """
    Loader for ingestion of generic CSV exports (e.g., from Excel or other tools).
    Expected columns: 'date', 'author', 'text', 'platform', 'rating'
    """
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self) -> List[Message]:
        try:
            df = pd.read_csv(self.file_path)
            messages = []
            
            for _, row in df.iterrows():
                # Handle potential missing values
                content = str(row.get('text', ''))
                if not content or content.lower() == 'nan':
                    continue

                msg = Message(
                    id=str(uuid.uuid4()),
                    source=str(row.get('platform', 'csv_import')).lower(),
                    content=content,
                    timestamp=pd.to_datetime(row.get('date', datetime.now())),
                    sender_id=str(row.get('author', 'Anonymous')),
                    metadata={
                        'original_rating': row.get('rating', None)
                    }
                )
                messages.append(msg)
                
            return messages
        except Exception as e:
            print(f"Error loading CSV {self.file_path}: {e}")
            return []
