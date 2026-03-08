import sys
import os
from providers.kiwi import KiwiProvider
from providers.amadeus import AmadeusProvider
from providers.skyscanner import SkyscannerProvider
from providers.google_flights import GoogleFlightsProvider

def perform_search(origin, destination, date):
    # Initialize all available providers
    providers = [
        KiwiProvider(),
        AmadeusProvider(),
        SkyscannerProvider(),
        GoogleFlightsProvider()
    ]
    
    all_results = []
    
    for provider in providers:
        try:
            results = provider.search(origin, destination, date)
            all_results.extend(results)
        except Exception as e:
            print(f"Error searching via {provider.name}: {e}")

    if not all_results:
        print("No flights found.")
        return

    # Sort all results by price
    all_results.sort(key=lambda x: x['price'])

    # ANSI Colors for Python output
    GREEN = '\033[0;32m'
    BLUE = '\033[0;34m'
    CYAN = '\033[0;36m'
    NC = '\033[0m'
    BOLD = '\033[1m'

    # Display results
    print(f"{BOLD}{'PROVIDER':<15} {'AIRLINE':<20} {'PRICE':<12} {'DURATION':<12} {'STOPS'}{NC}")
    print("-" * 70)

    for flight in all_results:
        provider_name = f"{flight['provider']}".ljust(15)
        airline = f"{flight['airline']}".ljust(20)
        price = f"R$ {flight['price']}".rjust(10)
        duration = f"{flight['duration']}".center(12)
        stops = f"{flight['stops']} stop" if flight['stops'] == 1 else f"{flight['stops']} stops"
        
        color = GREEN if flight['price'] < 2500 else NC
        
        print(f"{CYAN}{provider_name}{NC} {BOLD}{airline}{NC} {color}{price}{NC}   {duration}   {stops}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(1)
        
    origin_arg = sys.argv[1]
    dest_arg = sys.argv[2]
    date_arg = sys.argv[3]
    
    perform_search(origin_arg, dest_arg, date_arg)
