def get_mock_conversion_factor(currency):
    """
    Returns a simple conversion factor from BRL to the target currency for mock data.
    Based on March 2026 mid-market rates.
    """
    factors = {
        "BRL": 1.0,
        "USD": 0.19,
        "EUR": 0.16,
        "GBP": 0.14,
        "JPY": 30.0,
        "CAD": 0.26,
        "AUD": 0.27,
        "SEK": 1.75,
        "CHF": 0.15,
        "ARS": 270.0
    }
    return factors.get(currency.upper(), 1.0)

def get_mock_price_range(origin_details, dest_details):
    """
    Returns a realistic BRL base price range based on the route.
    Values are for ONE-WAY flights.
    """
    if not origin_details or not dest_details:
        return (1500, 3000)
    
    # Check if same country
    if origin_details['country'] == dest_details['country']:
        return (250, 950)
    
    # Continents mapping
    continents = {
        "Brazil": "SA", "Argentina": "SA", "Chile": "SA", "Colombia": "SA", "Peru": "SA",
        "Portugal": "EU", "France": "EU", "Spain": "EU", "Germany": "EU", "Netherlands": "EU", 
        "United Kingdom": "EU", "Italy": "EU", "Turkey": "EU", "Sweden": "EU",
        "United States": "NA", "Mexico": "NA", "Canada": "NA",
        "Japan": "AS", "Singapore": "AS", "China": "AS", "United Arab Emirates": "AS", "Qatar": "AS",
        "Australia": "OC"
    }
    
    reg_o = continents.get(origin_details['country'], "OTHER")
    reg_d = continents.get(dest_details['country'], "OTHER")
    
    # Intercontinental
    if reg_o != reg_d and reg_o != "OTHER" and reg_d != "OTHER":
        # Specific tuning for SA-EU (e.g. Brazil to Sweden)
        if (reg_o == "SA" and reg_d == "EU") or (reg_o == "EU" and reg_d == "SA"):
            return (3200, 5800)
        return (3500, 7500)
    
    # International short/medium (same continent)
    return (1200, 3200)

