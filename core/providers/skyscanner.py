from typing import List, Dict
import random
import sys
import os

from .base import FlightProvider
from .utils import get_mock_conversion_factor, get_mock_price_range

# Add parent dir to path to import airports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import airports

class SkyscannerProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Skyscanner"

    def search(self, origin: str, destination: str, date: str, return_date: str = None) -> List[Dict]:
        """
        Mock Skyscanner search implementation.
        """
        factor = get_mock_conversion_factor(self.currency)
        
        origin_details = airports.get_airport_details(origin)
        dest_details = airports.get_airport_details(destination)
        
        base_min, base_max = get_mock_price_range(origin_details, dest_details)
        
        if return_date:
            mult = random.uniform(1.7, 2.0)
            base_min = int(base_min * mult)
            base_max = int(base_max * mult)

        # Categorize airlines
        long_haul = ["Lufthansa", "Emirates", "Qatar Airways", "United", "TAP", "KLM", "Air France", "Iberia"]
        short_haul = ["Ryanair", "EasyJet", "Wizz Air", "Norwegian", "JetBlue", "Gol"]
        
        # Determine appropriate airlines
        threshold = 3000 if not return_date else 5500
        if base_min > threshold:
            available_airlines = long_haul
            stops_range = (1, 2)
        else:
            available_airlines = short_haul + long_haul
            stops_range = (0, 1)

        results = []
        for _ in range(random.randint(4, 8)):
            results.append({
                "provider": self.name,
                "airline": random.choice(available_airlines),
                "price": int(random.randint(base_min, base_max) * factor),
                "duration": f"{random.randint(10, 18)}h{random.randint(0, 59):02d}m" if base_min > threshold else f"{random.randint(2, 8)}h",
                "stops": random.randint(*stops_range),
                "origin": origin,
                "destination": destination,
                "date": date,
                "return_date": return_date
            })
        
        return results

