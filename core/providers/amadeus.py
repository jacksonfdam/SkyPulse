import sys
import os
from typing import List, Dict
import random
from amadeus import Client, ResponseError
from .base import FlightProvider
from .utils import get_mock_conversion_factor, get_mock_price_range

# Add parent dir to path to import airports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import airports

class AmadeusProvider(FlightProvider):
    @property
    def name(self) -> str:
        return "Amadeus"

    def search(self, origin: str, destination: str, date: str, return_date: str = None) -> List[Dict]:
        if not self.is_live or not self.api_secret:
            return self._mock_search(origin, destination, date, return_date)

        try:
            amadeus = Client(
                client_id=self.api_key,
                client_secret=self.api_secret
            )
            
            try:
                d, m, y = date.split('/')
                formatted_date = f"{y}-{m}-{d}"
            except:
                formatted_date = date

            params = {
                "originLocationCode": origin,
                "destinationLocationCode": destination,
                "departureDate": formatted_date,
                "adults": 1,
                "currencyCode": self.currency
            }

            if return_date:
                try:
                    rd, rm, ry = return_date.split('/')
                    params["returnDate"] = f"{ry}-{rm}-{rd}"
                except:
                    params["returnDate"] = return_date

            response = amadeus.shopping.flight_offers_search.get(**params)
            
            results = []
            for offer in response.data:
                results.append({
                    "provider": self.name,
                    "airline": offer['itineraries'][0]['segments'][0]['carrierCode'],
                    "price": int(float(offer['price']['total'])),
                    "duration": offer['itineraries'][0]['duration'],
                    "stops": len(offer['itineraries'][0]['segments']) - 1,
                    "date": date,
                    "return_date": return_date,
                    "origin": origin,
                    "destination": destination
                })
            return results
        except ResponseError as error:
            return self._mock_search(origin, destination, date, return_date)
        except Exception as e:
            return self._mock_search(origin, destination, date, return_date)

    def _mock_search(self, origin, destination, date, return_date=None):
        factor = get_mock_conversion_factor(self.currency)

        origin_details = airports.get_airport_details(origin)
        dest_details = airports.get_airport_details(destination)

        base_min, base_max = get_mock_price_range(origin_details, dest_details)

        # Realistic Round Trip pricing (not just 2x, often slightly cheaper or more complex)
        if return_date:
            price_multiplier = random.uniform(1.8, 2.1)
            base_min = int(base_min * price_multiplier)
            base_max = int(base_max * price_multiplier)

        long_haul = ["Emirates", "Qatar Airways", "United", "Delta", "British Airways", "Lufthansa"]
        short_haul = ["American Airlines", "Air Canada"]

        threshold = 3000 if not return_date else 6000
        if base_min > threshold:
            available_airlines = long_haul
            stops_range = (1, 2)
        else:
            available_airlines = short_haul + long_haul
            stops_range = (0, 2)

        results = []
        for _ in range(random.randint(2, 5)):
            price = int(random.randint(base_min, base_max) * factor)
            results.append({
                "provider": f"{self.name} (mock)",
                "airline": random.choice(available_airlines),
                "price": price,
                "duration": f"{random.randint(11, 18)}h" if base_min > threshold else f"{random.randint(4, 10)}h",
                "stops": random.randint(*stops_range),
                "origin": origin,
                "destination": destination,
                "date": date,
                "return_date": return_date
            })
        return results



