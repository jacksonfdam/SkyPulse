from typing import List, Dict
import random
import sys
import os

from .base import FlightProvider
from .utils import get_mock_conversion_factor, get_mock_price_range

# Add parent dir to path to import airports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import airports

class GoogleFlightsProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "GoogleFlights"

    def search(self, origin: str, destination: str, date: str, return_date: str = None) -> List[Dict]:
        """
        Mock Google Flights search implementation.
        """
        factor = get_mock_conversion_factor(self.currency)
        
        origin_details = airports.get_airport_details(origin)
        dest_details = airports.get_airport_details(destination)
        
        base_min, base_max = get_mock_price_range(origin_details, dest_details)
        
        if return_date:
            mult = random.uniform(1.8, 2.2)
            base_min = int(base_min * mult)
            base_max = int(base_max * mult)

        long_haul = ["American Airlines", "Air Canada", "Turkish Airlines", "Finnair", "British Airways", "Lufthansa"]
        short_haul = ["United", "Delta", "JetBlue", "Southwest"]
        
        threshold = 3000 if not return_date else 6000
        if base_min > threshold:
            available_airlines = long_haul
            stops_range = (1, 2)
        else:
            available_airlines = short_haul + long_haul
            stops_range = (0, 2)

        results = []
        for _ in range(random.randint(3, 7)):
            results.append({
                "provider": self.name,
                "airline": random.choice(available_airlines),
                "price": int(random.randint(base_min, base_max) * factor),
                "duration": f"{random.randint(12, 20)}h" if base_min > threshold else f"{random.randint(3, 10)}h",
                "stops": random.randint(*stops_range),
                "origin": origin,
                "destination": destination,
                "date": date,
                "return_date": return_date
            })
        
        return results

