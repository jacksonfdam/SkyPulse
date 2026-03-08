#!/bin/bash

# --- SkyPulse CLI ---
# A futuristic terminal-based flight search system.

# Colors (ANSI)
CYAN='\033[38;5;51m'
MAGENTA='\033[38;5;201m'
GREEN='\033[38;5;82m'
RED='\033[38;5;196m'
YELLOW='\033[38;5;226m'
BLUE='\033[38;5;21m'
ORANGE='\033[38;5;208m'
BOLD='\033[1m'
BLINK='\033[5m'
NC='\033[0m'

BANNER_PATH="assets/banner.txt"

show_scanner() {
    local message=$1
    echo -ne "${MAGENTA}${BOLD}[SYSTEM]${NC} ${CYAN}${message}${NC}"
    for i in {1..3}; do
        sleep 0.2
        echo -ne "${MAGENTA}.${NC}"
    done
    echo -e "\n"
}

# Display Banner
CURRENCY=$(python3 -c "import sys; sys.path.append('core'); import session; print(session.get_currency())")
if [ -f "$BANNER_PATH" ]; then
    echo -e "${CYAN}"
    cat "$BANNER_PATH"
    echo -e "${NC}"
    echo -e "${MAGENTA}${BOLD}>> NETWORK STATUS: ${GREEN}ENCRYPTED${NC} | ${MAGENTA}VERSION: ${CYAN}2.0.7-BETA${NC} | ${MAGENTA}CURRENCY: ${YELLOW}${CURRENCY}${NC}\n"
else
    echo -e "${CYAN}${BOLD}=== SkyPulse CLI ===${NC}\n"
fi

# Subcommand handling
COMMAND=$1
shift

case $COMMAND in
    currency)
        NEW_CURR=$1
        if [[ -z "$NEW_CURR" ]]; then
            echo -e "${RED}Usage: ./skypulse.sh currency [USD/BRL/EUR/etc]${NC}"
            exit 1
        fi
        python3 -c "import sys; sys.path.append('core'); import session; session.set_currency('$NEW_CURR')"
        echo -e "${GREEN}[✓] Session currency set to $NEW_CURR${NC}"
        ;;
    search)
        ORIGIN=$1
        DESTINATION=$2
        DATE=$3
        
        if [[ -z "$ORIGIN" || -z "$DESTINATION" || -z "$DATE" ]]; then
            echo -e "${RED}Usage: ./skypulse.sh search [ORIGIN] [DEST] [DATE/RANGE]${NC}"
            echo -e "Example: ./skypulse.sh search GRU NYC 15/04/2026"
            echo -e "Range:   ./skypulse.sh search GRU NYC 15/04/2026-22/04/2026"
            exit 1
        fi
        
        show_scanner "INTERCEPTING PACKETS FOR $ORIGIN -> $DESTINATION"
        python3 core/search.py "$ORIGIN" "$DESTINATION" "$DATE"
        ;;
    
    alert)
        ORIGIN=$1
        DESTINATION=$2
        DATE=$3
        PRICE=$4
        
        if [[ -z "$ORIGIN" || -z "$DESTINATION" || -z "$DATE" || -z "$PRICE" ]]; then
            echo -e "${RED}Usage: ./skypulse.sh alert [ORIGIN] [DEST] [DATE] [MAX_PRICE]${NC}"
            exit 1
        fi
        
        if python3 core/alerts.py create "$ORIGIN" "$DESTINATION" "$DATE" "$PRICE"; then
            echo -e "${GREEN}[✓] Alert created for $ORIGIN → $DESTINATION below R$ $PRICE${NC}"
        else
            echo -e "${RED}[✗] Failed to create alert.${NC}"
        fi
        ;;
        
    check)
        python3 core/alerts.py check
        ;;

    codes)
        QUERY=$1
        if [[ -z "$QUERY" ]]; then
            echo -e "${RED}Usage: ./skypulse.sh codes [CITY/COUNTRY/CODE]${NC}"
            exit 1
        fi
        python3 core/airports.py "$QUERY"
        ;;
        
    *)
        echo -e "${BOLD}Available commands:${NC}"
        echo -e "  ${CYAN}search${NC} [ORIGIN] [DEST] [DATE]       - Search for flights"
        echo -e "  ${CYAN}alert${NC}  [ORIGIN] [DEST] [DATE] [PRICE] - Create a price alert"
        echo -e "  ${CYAN}check${NC}                          - Run all price alerts"
        echo -e "  ${CYAN}codes${NC}  [QUERY]                  - Search for airport codes"
        ;;
esac
