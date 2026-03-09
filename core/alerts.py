import sqlite3
import os
import sys
from rich.console import Console
from rich.text import Text
from rich.panel import Panel

# Add core to path to import session
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import session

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
        return []

def check_alerts():
    console = Console()
    alerts = list_alerts()
    
    PRIMARY = "#00ff88"
    MUTED = "#4aff99"
    POSITIVE = "#00ff66"
    NEGATIVE = "#ff4d4d"

    if not alerts:
        console.print(f"[{NEGATIVE}]> NO ACTIVE ALERTS IN THE CHAIN.[/{NEGATIVE}]")
        return

    console.print(f"[{PRIMARY}]> PROCESSING {len(alerts)} ACTIVE ALERTS[/{PRIMARY}]\n")

    from providers.kiwi import KiwiProvider
    from providers.amadeus import AmadeusProvider
    from providers.skyscanner import SkyscannerProvider
    from providers.google_flights import GoogleFlightsProvider

    providers = [KiwiProvider(), AmadeusProvider(), SkyscannerProvider(), GoogleFlightsProvider()]
    
    current_currency = session.get_currency()

    for alert_id, origin, dest, date, max_price in alerts:
        # Mode 1 - Timeline View Marker
        header_text = Text()
        header_text.append("● ", style=f"bold {PRIMARY}")
        header_text.append(f"[ {origin} → {dest} ] ", style=f"bold {PRIMARY}")
        header_text.append(f"TARGET: {current_currency} {max_price} ", style="bold")
        header_text.append(f"[ {date} ]", style=MUTED)
        console.print(header_text)
        
        console.print(f"[{PRIMARY}]│[/{PRIMARY}]")

        found_match = False
        lowest_price = float('inf')

        for provider in providers:
            try:
                results = provider.search(origin, dest, date)
                for flight in results:
                    if flight['price'] < lowest_price:
                        lowest_price = flight['price']
                    
                    if flight['price'] <= max_price:
                        found_match = True
                        match_text = Text()
                        match_text.append(f"├─ ", style=PRIMARY)
                        match_text.append("[MATCH] ", style=f"bold {POSITIVE}")
                        match_text.append(f"{flight['provider']} - {flight['airline']}: ", style="")
                        match_text.append(f"{current_currency} {flight['price']}", style=f"bold {POSITIVE}")
                        console.print(match_text)
            except:
                continue

        if not found_match:
            console.print(f"[{PRIMARY}]├─[/{PRIMARY}] [{NEGATIVE}]NEGATIVE[/{NEGATIVE}] Lowest: {current_currency} {lowest_price}")
        
        console.print(f"[{PRIMARY}]│[/{PRIMARY}]")
        console.print(f"[{PRIMARY}]──────────────────────────────────────────[/{PRIMARY}]")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(1)
        
    action = sys.argv[1]
    
    if action == "create" and len(sys.argv) == 6:
        success = create_alert(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
        sys.exit(0 if success else 1)
            
    elif action == "list":
        alerts = list_alerts()
        for a in alerts:
            print(f"ID {a[0]}: {a[1]} -> {a[2]} on {a[3]} | Max Price: {a[4]}")

    elif action == "check":
        check_alerts()
