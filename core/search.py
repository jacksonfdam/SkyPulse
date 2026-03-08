import sys
import os
from datetime import datetime, timedelta
from providers.kiwi import KiwiProvider
from providers.amadeus import AmadeusProvider
from providers.skyscanner import SkyscannerProvider
from providers.google_flights import GoogleFlightsProvider
from airports import resolve_to_codes
import session

def parse_dates(date_str):
    """
    Parses a date or date range.
    Supports: "15/04/2026" or "15/04/2026-20/04/2026"
    """
    if '-' in date_str:
        start_str, end_str = date_str.split('-')
        start = datetime.strptime(start_str, "%d/%m/%Y")
        end = datetime.strptime(end_str, "%d/%m/%Y")
        delta = end - start
        return [(start + timedelta(days=i)).strftime("%d/%m/%Y") for i in range(delta.days + 1)]
    return [date_str]

def perform_search(origin_query, dest_query, date_query):
    # Resolve cities/countries to codes
    origins = resolve_to_codes(origin_query)
    destinations = resolve_to_codes(dest_query)
    dates = parse_dates(date_query)
    
    # Initialize all available providers
    providers = [
        KiwiProvider(),
        AmadeusProvider(),
        SkyscannerProvider(),
        GoogleFlightsProvider()
    ]
    
    # ANSI Colors
    CYAN = '\033[38;5;51m'
    MAGENTA = '\033[38;5;201m'
    GREEN = '\033[38;5;82m'
    YELLOW = '\033[38;5;226m'
    NC = '\033[0m'
    BOLD = '\033[1m'
    BLINK = '\033[5m'

    print(f"{MAGENTA}{BOLD}>>> DECRYPTING TRAFFIC FOR {len(origins)}x{len(destinations)} NODES OVER {len(dates)} DAYS{NC}")
    
    all_results = []
    
    for origin in origins:
        for dest in destinations:
            for date in dates:
                for provider in providers:
                    try:
                        results = provider.search(origin, dest, date)
                        all_results.extend(results)
                    except:
                        pass

    if not all_results:
        print(f"{BOLD}{'\033[38;5;196m'}[!] NO DATA PACKETS FOUND.{NC}")
        return

    # Sort all results by price
    all_results.sort(key=lambda x: x['price'])
    
    current_currency = session.get_currency()

    # Display results
    print(f"\n{BOLD}{'PROVIDER':<15} {'DEPARTURE':<10} {'ROUTE':<12} {'AIRLINE':<18} {'PRICE':<12} {'STOPS'}{NC}")
    print(f"{MAGENTA}{'=' * 80}{NC}")

    for flight in all_results:
        provider_name = f"{flight['provider']}".ljust(15)
        route = f"{flight.get('origin', '???')}->{flight.get('destination', '???')}".center(12)
        airline = f"{flight['airline']}".ljust(18)
        price = f"{current_currency} {flight['price']}".rjust(10)
        date = flight.get('date', '??/??/??')
        stops = f"{flight['stops']} stop" if flight['stops'] == 1 else f"{flight['stops']} stops"
        
        color = GREEN if flight['price'] < 2500 else NC
        
        # Determine some decorative highlights
        prefix = f"{MAGENTA}┃{NC}"
        if flight['price'] == all_results[0]['price']:
            prefix = f"{GREEN}★{NC}" # Best deal

        print(f"{prefix} {CYAN}{provider_name}{NC} {YELLOW}{date}{NC} {route} {BOLD}{airline}{NC} {color}{price}{NC}   {stops}")

    print(f"{MAGENTA}{'=' * 80}{NC}")
    print(f"{CYAN}{BOLD}>>> {len(all_results)} DATA POINTS AGGREGATED.{NC}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(1)
        
    origin_arg = sys.argv[1]
    dest_arg = sys.argv[2]
    date_arg = sys.argv[3]
    
    perform_search(origin_arg, dest_arg, date_arg)
