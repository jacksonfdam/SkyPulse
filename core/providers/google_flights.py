from typing import List, Dict
import random
from .base import FlightProvider

class GoogleFlightsProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "GoogleFlights"

    def search(self, origin: str, destination: str, date: str) -> List[Dict]:
        """
        Mock Google Flights search implementation.
        """
        airlines = ["American Airlines", "Air Canada", "Turkish Airlines", "Finnair"]
        results = []
        
        for _ in range(random.randint(3, 7)):
            results.append({
                "provider": self.name,
                "airline": random.choice(airlines),
                "price": random.randint(1500, 3100),
                "duration": f"{random.randint(10, 16)}h{random.randint(0, 59):02d}m",
                "stops": random.randint(1, 2),
                "origin": origin,
                "destination": destination,
                "date": date
            })
        
        return results
