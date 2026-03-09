import sys
import os
from typing import List, Dict
import random
import requests
from .base import FlightProvider
from .utils import get_mock_conversion_factor, get_mock_price_range

# Add parent dir to path to import airports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import airports

class KiwiProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Kiwi"

    def search(self, origin: str, destination: str, date: str, return_date: str = None) -> List[Dict]:
        if not self.is_live:
            return self._mock_search(origin, destination, date, return_date)

        try:
            url = "https://tequila-api.kiwi.com/v2/search"
            headers = {"apikey": self.api_key}
            params = {
                "fly_from": origin,
                "fly_to": destination,
                "date_from": date,
                "date_to": date,
                "curr": self.currency
            }

            if return_date:
                params["return_from"] = return_date
                params["return_to"] = return_date
            
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for flight in data.get("data", []):
                results.append({
                    "provider": self.name,
                    "airline": flight.get("airlines", ["N/A"])[0],
                    "price": int(flight.get("price")),
                    "duration": flight.get("duration", {}).get("total", "N/A"),
                    "stops": len(flight.get("route", [])) - 1,
                    "date": date,
                    "return_date": return_date,
                    "origin": origin,
                    "destination": destination
                })
            return results
        except Exception as e:
            return self._mock_search(origin, destination, date, return_date)

    def _mock_search(self, origin, destination, date, return_date=None):
        factor = get_mock_conversion_factor(self.currency)

        origin_details = airports.get_airport_details(origin)
        dest_details = airports.get_airport_details(destination)

        base_min, base_max = get_mock_price_range(origin_details, dest_details)

        # Realistic Round Trip pricing
        if return_date:
            price_multiplier = random.uniform(1.8, 2.2)
            base_min = int(base_min * price_multiplier)
            base_max = int(base_max * price_multiplier)

        long_haul = ["TAP", "Lufthansa", "Iberia", "Air France", "KLM", "British Airways"]
        short_haul = ["Gol", "LATAM", "Azul"]

        threshold = 3000 if not return_date else 6000
        if base_min > threshold:
            available_airlines = long_haul
            stops_range = (1, 2)
        else:
            available_airlines = short_haul + long_haul
            stops_range = (0, 2)

        results = []
        for _ in range(random.randint(3, 6)):
            results.append({
                "provider": f"{self.name} (mock)",
                "airline": random.choice(available_airlines),
                "price": int(random.randint(base_min, base_max) * factor),
                "duration": f"{random.randint(10, 18)}h" if base_min > threshold else f"{random.randint(2, 6)}h",
                "stops": random.randint(*stops_range),
                "origin": origin,
                "destination": destination,
                "date": date,
                "return_date": return_date
            })
        return results



