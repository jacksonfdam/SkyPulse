from typing import List, Dict
from abc import ABC, abstractmethod
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class FlightProvider(ABC):
    def __init__(self):
        self.api_key = os.getenv(f"{self.name.upper()}_API_KEY")
        # Specialized for Amadeus
        self.api_secret = os.getenv(f"{self.name.upper()}_API_SECRET")
        self.is_live = bool(self.api_key)

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def search(self, origin: str, destination: str, date: str) -> List[Dict]:
        """
        Search for flights and return a list of standardized results.
        Standard Result Format:
        {
            "provider": str,
            "airline": str,
            "price": int,
            "duration": str,
            "stops": int,
            "date": str
        }
        """
        pass
