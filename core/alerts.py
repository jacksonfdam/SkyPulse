import sqlite3
import os
import sys
from search import perform_search

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'skypulse.db')

def create_alert(origin, destination, date, max_price):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO alerts (origin, destination, date, max_price)
            VALUES (?, ?, ?, ?)
        ''', (origin, destination, date, float(max_price)))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error creating alert: {e}")
        return False

def list_alerts():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, origin, destination, date, max_price FROM alerts')
        alerts = cursor.fetchall()
        conn.close()
        return alerts
    except Exception as e:
        print(f"Error listing alerts: {e}")
        return []

def check_alerts():
    alerts = list_alerts()
    if not alerts:
        print("No active alerts to check.")
        return

    # ANSI Colors
    GREEN = '\033[0;32m'
    RED = '\033[0;31m'
    YELLOW = '\033[1;33m'
    BOLD = '\033[1m'
    NC = '\033[0m'

    print(f"{YELLOW}> Processing {len(alerts)} alerts...{NC}\n")

    from providers.kiwi import KiwiProvider
    from providers.amadeus import AmadeusProvider
    from providers.skyscanner import SkyscannerProvider
    from providers.google_flights import GoogleFlightsProvider

    providers = [KiwiProvider(), AmadeusProvider(), SkyscannerProvider(), GoogleFlightsProvider()]

    for alert_id, origin, dest, date, max_price in alerts:
        print(f"{BOLD}[Alert #{alert_id}]{NC} {origin} -> {dest} ({date}) | Target: R$ {max_price}")
        
        found_match = False
        lowest_price = float('inf')
        best_flight = None

        for provider in providers:
            try:
                results = provider.search(origin, dest, date)
                for flight in results:
                    if flight['price'] < lowest_price:
                        lowest_price = flight['price']
                        best_flight = flight
                    
                    if flight['price'] <= max_price:
                        found_match = True
                        print(f"  {GREEN}[✓] MATCH FOUND!{NC} {flight['provider']} - {flight['airline']}: {BOLD}R$ {flight['price']}{NC}")
            except:
                continue

        if not found_match:
            print(f"  {RED}[-] No flights below R$ {max_price} found.{NC} Lowest: R$ {lowest_price}")
        print("-" * 40)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(1)
        
    action = sys.argv[1]
    
    if action == "create" and len(sys.argv) == 6:
        success = create_alert(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
        sys.exit(0 if success else 1)
            
    elif action == "list":
        alerts = list_alerts()
        if not alerts:
            print("No active alerts.")
        else:
            for a in alerts:
                print(f"ID {a[0]}: {a[1]} -> {a[2]} on {a[3]} | Max Price: R$ {a[4]}")

    elif action == "check":
        check_alerts()
