#!/bin/bash

# --- SkyPulse CLI ---
# A futuristic terminal-based flight search system.

# Colors (ANSI)
CYAN='\033[0;36m'
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BOLD='\033[1m'
NC='\033[0m' # No Color

BANNER_PATH="assets/banner.txt"

# Display Banner
if [ -f "$BANNER_PATH" ]; then
    echo -e "${CYAN}"
    cat "$BANNER_PATH"
    echo -e "${NC}"
else
    echo -e "${CYAN}${BOLD}=== SkyPulse CLI ===${NC}\n"
fi

# Subcommand handling
COMMAND=$1
shift

case $COMMAND in
    search)
        ORIGIN=$1
        DESTINATION=$2
        DATE=$3
        
        if [[ -z "$ORIGIN" || -z "$DESTINATION" || -z "$DATE" ]]; then
            echo -e "${RED}Usage: ./skypulse.sh search [ORIGIN] [DEST] [DATE]${NC}"
            echo -e "Example: ./skypulse.sh search GRU LIS 15/04/2026"
            exit 1
        fi
        
        echo -e "${YELLOW}> Searching flights $ORIGIN → $DESTINATION ($DATE)${NC}\n"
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
