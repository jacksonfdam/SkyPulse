import sys
import os
from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

from providers.kiwi import KiwiProvider
from providers.amadeus import AmadeusProvider
from providers.skyscanner import SkyscannerProvider
from providers.google_flights import GoogleFlightsProvider
from airports import resolve_to_codes
import session

def parse_dates(date_str):
    if not date_str:
        return [None]
    if '-' in date_str:
        start_str, end_str = date_str.split('-')
        start = datetime.strptime(start_str, "%d/%m/%Y")
        end = datetime.strptime(end_str, "%d/%m/%Y")
        delta = end - start
        return [(start + timedelta(days=i)).strftime("%d/%m/%Y") for i in range(delta.days + 1)]
    return [date_str]

def perform_search(origin_query, dest_query, date_query, return_query=None):

    console = Console()
    
    # UI Style Guide Colors
    PRIMARY = "#00ff88"
    MUTED = "#4aff99"
    POSITIVE = "#00ff66"
    NEGATIVE = "#ff4d4d"

    origins = resolve_to_codes(origin_query)
    destinations = resolve_to_codes(dest_query)
    dates = parse_dates(date_query)
    return_dates = parse_dates(return_query) if return_query else [None]
    
    providers = [
        KiwiProvider(),
        AmadeusProvider(),
        SkyscannerProvider(),
        GoogleFlightsProvider()
    ]
    
    search_type = "ROUND TRIP" if return_query else "ONE WAY"
    console.print(f"[{PRIMARY}]> DECRYPTING TRAFFIC FOR {len(origins)}x{len(destinations)} NODES ({search_type})[/{PRIMARY}]")
    
    all_results = []
    
    for origin in origins:
        for dest in destinations:
            for date in dates:
                for r_date in return_dates:
                    for provider in providers:
                        try:
                            results = provider.search(origin, dest, date, r_date)
                            all_results.extend(results)
                        except Exception as e:
                            # print(f"Error in {provider.name}: {e}")
                            pass

    if not all_results:
        console.print(f"[bold {NEGATIVE}]> [!] NO DATA PACKETS FOUND.[/{NEGATIVE}]")
        return

    all_results.sort(key=lambda x: x['price'])
    current_currency = session.get_currency()

    # Mode 2 - Dashboard Panel
    title_text = f"> INTERCEPTED DATA POINTS ({search_type})"
    table = Table(
        title=Text(title_text, style=f"bold {PRIMARY}"),
        box=box.ASCII_DOUBLE_HEAD,
        border_style=PRIMARY,
        header_style=f"bold {PRIMARY}",
        expand=True
    )

    table.add_column("PROVIDER", style=MUTED)
    table.add_column("DEPARTURE", style=PRIMARY)
    if return_query:
        table.add_column("RETURN", style=PRIMARY)
    table.add_column("ROUTE", justify="center")
    table.add_column("AIRLINE", style="bold")
    table.add_column("PRICE", justify="right")
    table.add_column("STOPS", style=MUTED)

    for i, flight in enumerate(all_results):
        provider_name = flight['provider']
        route = f"{flight.get('origin', '???')} ⇄ {flight.get('destination', '???')}" if return_query else f"{flight.get('origin', '???')} → {flight.get('destination', '???')}"
        airline = flight['airline']
        price_val = flight['price']
        price_str = f"{current_currency} {price_val:,}".replace(",", ".")
        date = flight.get('date', '??/??/??')
        ret_date = flight.get('return_date', '??/??/??')
        stops = f"{flight['stops']} STOPS" if flight['stops'] != 1 else "1 STOP"
        
        # Adjust price style thresholds for round trips
        threshold = 2500 if not return_query else 5000
        price_style = POSITIVE if price_val < threshold else "white"
        
        # Best deal marker
        if i == 0:
            provider_name = f"● {provider_name}"
            price_style = f"bold {POSITIVE}"

        row_data = [
            provider_name,
            date
        ]
        if return_query:
            row_data.append(ret_date)
            
        row_data.extend([
            route,
            airline,
            Text(price_str, style=price_style),
            stops
        ])
        
        table.add_row(*row_data)

    console.print(table)
    console.print(f"[{PRIMARY}]> {len(all_results)} DATA POINTS AGGREGATED.[/{PRIMARY}]")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(1)
    
    ret_date = sys.argv[4] if len(sys.argv) > 4 else None
    perform_search(sys.argv[1], sys.argv[2], sys.argv[3], ret_date)

