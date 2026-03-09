import json
import os
import sys

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'airports.json')

def load_airports():
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

def search_airports(query):
    airports = load_airports()
    query = query.upper()
    results = []
    
    for a in airports:
        if (query in a['code'].upper() or 
            query in a['city'].upper() or 
            query in a['country'].upper()):
            results.append(a)
    return results

def get_airport_details(code):
    airports = load_airports()
    code = code.upper()
    for a in airports:
        if a['code'] == code:
            return a
    return None

def resolve_to_codes(query):
    """
    Resolves a query (can be code, city, or country) to a list of IATA codes.
    """
    airports = load_airports()
    query = query.upper()
    
    # First, check if the query is a direct IATA code
    for a in airports:
        if a['code'].upper() == query:
            return [query]
            
    # Then check if it's a city or country
    codes = []
    for a in airports:
        if (query in a['city'].upper() or 
            query in a['country'].upper()):
            codes.append(a['code'])
    return codes if codes else [query] # Default to the query if no match

if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Just list all codes for bash completion
        airports = load_airports()
        print(" ".join([a['code'] for a in airports]))
        sys.exit(0)

    query = sys.argv[1]
    matches = search_airports(query)
    
    if not matches:
        print(f"No airports found matching '{query}'")
    else:
        # ANSI Colors
        CYAN = '\033[0;36m'
        NC = '\033[0m'
        BOLD = '\033[1m'
        
        print(f"{BOLD}{'CODE':<6} {'CITY':<20} {'COUNTRY'}{NC}")
        print("-" * 40)
        for m in matches:
            print(f"{CYAN}{m['code']:<6}{NC} {m['city']:<20} {m['country']}")
