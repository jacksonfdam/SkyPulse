from typing import List, Dict
import random
import requests
from .base import FlightProvider

class KiwiProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Kiwi"

    def search(self, origin: str, destination: str, date: str) -> List[Dict]:
        """
        Search via Kiwi Tequila API if KIWI_API_KEY is present, else mock.
        """
        if not self.is_live:
            return self._mock_search(origin, destination, date)

        try:
            # Tequila API URL
            url = "https://tequila-api.kiwi.com/v2/search"
            headers = {"apikey": self.api_key}
            params = {
                "fly_from": origin,
                "fly_to": destination,
                "date_from": date,
                "date_to": date,
                "curr": self.currency
            }
            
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
                    "date": date
                })
            return results
        except Exception as e:
            print(f"Error in Kiwi live search: {e}")
            return self._mock_search(origin, destination, date)

    def _mock_search(self, origin, destination, date):
        airlines = ["TAP", "Lufthansa", "Iberia", "Air France", "KLM", "Gol"]
        results = []
        for _ in range(random.randint(3, 6)):
            results.append({
                "provider": f"{self.name} (mock)",
                "airline": random.choice(airlines),
                "price": random.randint(1800, 3500),
                "duration": f"{random.randint(9, 15)}h{random.randint(0, 59):02d}m",
                "stops": random.randint(0, 2),
                "origin": origin,
                "destination": destination,
                "date": date
            })
        return results
