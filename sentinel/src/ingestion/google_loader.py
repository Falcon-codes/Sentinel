import json
from datetime import datetime
from typing import List
from ..ingestion.models import Message
from ..ingestion.loader import BaseLoader

class GoogleBusinessLoader(BaseLoader):
    """
    Loader designed to ingest reviews from Google Business Profile API JSON structure.
    Simulates fetching from the 'accounts/{accountId}/locations/{locationId}/reviews' endpoint.
    """
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self) -> List[Message]:
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            messages = []
            # Google API usually returns a list under 'reviews' key
            reviews = data.get('reviews', [])
            
            for review in reviews:
                # Map Google JSON fields to our Message schema
                # Google structure: { "reviewId": "...", "comment": "...", "createTime": "...", "reviewer": { "displayName": "..." } }
                
                msg = Message(
                    id=review.get('reviewId'),
                    source='google_review',
                    content=review.get('comment', '') or "(No text content)",
                    timestamp=self._parse_time(review.get('createTime')),
                    sender_id=review.get('reviewer', {}).get('displayName', 'Anonymous'),
                    metadata={
                        'star_rating': review.get('starRating'),
                        'location': review.get('name', '').split('/')[3] if 'name' in review else 'unknown'
                    }
                )
                messages.append(msg)
            
            return messages
        except FileNotFoundError:
            print(f"Error: File {self.file_path} not found.")
            return []

    def _parse_time(self, time_str: str) -> datetime:
        # Example format: 2023-10-05T14:48:00.000Z
        try:
            return datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%S.%fZ")
        except:
            return datetime.now()
