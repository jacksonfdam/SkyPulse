import json
import os

SESSION_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', '.session')

def get_session_data():
    if not os.path.exists(SESSION_FILE):
        return {"currency": "BRL"}
    try:
        with open(SESSION_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"currency": "BRL"}

def set_currency(currency):
    data = get_session_data()
    data["currency"] = currency.upper()
    os.makedirs(os.path.dirname(SESSION_FILE), exist_ok=True)
    with open(SESSION_FILE, 'w') as f:
        json.dump(data, f)

def get_currency():
    return get_session_data().get("currency", "BRL")
