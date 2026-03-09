from typing import List, Dict
from abc import ABC, abstractmethod
import os
from dotenv import load_dotenv
import sys

# Add parent dir to path to import session
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import session

# Load .env file
load_dotenv()

class FlightProvider(ABC):
    def __init__(self):
        self.api_key = os.getenv(f"{self.name.upper()}_API_KEY")
        self.api_secret = os.getenv(f"{self.name.upper()}_API_SECRET")
        self.is_live = bool(self.api_key)
        self.currency = session.get_currency()

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def search(self, origin: str, destination: str, date: str, return_date: str = None) -> List[Dict]:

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
