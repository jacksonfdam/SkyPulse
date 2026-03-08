from typing import List, Dict
import random
from .base import FlightProvider

class SkyscannerProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Skyscanner"

    def search(self, origin: str, destination: str, date: str) -> List[Dict]:
        """
        Mock Skyscanner search implementation.
        """
        airlines = ["Ryanair", "EasyJet", "Wizz Air", "Norwegian", "JetBlue"]
        results = []
        
        for _ in range(random.randint(4, 8)):
            results.append({
                "provider": self.name,
                "airline": random.choice(airlines),
                "price": random.randint(1200, 2800),
                "duration": f"{random.randint(8, 14)}h{random.randint(0, 59):02d}m",
                "stops": random.randint(0, 1),
                "origin": origin,
                "destination": destination,
                "date": date
            })
        
        return results
