from typing import List, Dict
import random
from amadeus import Client, ResponseError
from .base import FlightProvider

class AmadeusProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Amadeus"

    def search(self, origin: str, destination: str, date: str) -> List[Dict]:
        """
        Search via Amadeus API if keys are present, else mock.
        """
        if not self.is_live or not self.api_secret:
            return self._mock_search(origin, destination, date)

        try:
            amadeus = Client(
                client_id=self.api_key,
                client_secret=self.api_secret
            )
            
            # Formatting date (expects YYYY-MM-DD)
            # Assuming input is DD/MM/YYYY
            try:
                d, m, y = date.split('/')
                formatted_date = f"{y}-{m}-{d}"
            except:
                formatted_date = date

            response = amadeus.shopping.flight_offers_search.get(
                originLocationCode=origin,
                destinationLocationCode=destination,
                departureDate=formatted_date,
                adults=1,
                currencyCode=self.currency
            )
            
            results = []
            for offer in response.data:
                results.append({
                    "provider": self.name,
                    "airline": offer['itineraries'][0]['segments'][0]['carrierCode'],
                    "price": int(float(offer['price']['total'])),
                    "duration": offer['itineraries'][0]['duration'],
                    "stops": len(offer['itineraries'][0]['segments']) - 1,
                    "date": date
                })
            return results
        except ResponseError as error:
            print(f"Amadeus API Error: {error}")
            return self._mock_search(origin, destination, date)
        except Exception as e:
            print(f"Error in Amadeus live search: {e}")
            return self._mock_search(origin, destination, date)

    def _mock_search(self, origin, destination, date):
        airlines = ["Emirates", "Qatar Airways", "United", "Delta", "British Airways"]
        results = []
        for _ in range(random.randint(2, 5)):
            results.append({
                "provider": f"{self.name} (mock)",
                "airline": random.choice(airlines),
                "price": random.randint(2100, 4200),
                "duration": f"{random.randint(11, 18)}h{random.randint(0, 59):02d}m",
                "stops": random.randint(1, 2),
                "origin": origin,
                "destination": destination,
                "date": date
            })
        return results
