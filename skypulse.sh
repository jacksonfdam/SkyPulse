#!/bin/bash

# --- SkyPulse CLI v2.1 (Cyber Intel Edition) ---
# MIT License - Copyright (c) 2026 SkyPulse Contributors

# UI Style Guide Colors
PRIMARY='\033[38;5;48m'   # Neon Green #00ff88
MUTED='\033[38;5;84m'     # Muted Green #4aff99
POSITIVE='\033[38;5;47m'  # Positive #00ff66
NEGATIVE='\033[38;5;196m' # Negative #ff4d4d
NC='\033[0m'              # No Color
BOLD='\033[1m'

BANNER_PATH="assets/banner.txt"

show_scanner() {
    local message=$1
    echo -ne "${PRIMARY}${BOLD}> ${NC}${MUTED}${message}${NC}"
    for i in {1..5}; do
        sleep 0.1
        echo -ne "${PRIMARY}█${NC}"
    done
    echo -e "\n"
}

# 1. Top Navigation Bar
echo -e "${PRIMARY}${BOLD}[ THE MAP ]   [ THE CHAIN ]   [ THE VAULT ]${NC}"
echo -e "${MUTED}─────────────────────────────────────────────────────────────────${NC}"

# 2. Header
CURRENCY=$(python3 -c "import sys; sys.path.append('core'); import session; print(session.get_currency())")
echo -e "${PRIMARY}${BOLD}> SKY PULSE MONITOR${NC} ${MUTED}(v2.1-INTEL)${NC} | ${PRIMARY}CURRENCY: ${CURRENCY}${NC}"

# Subcommand handling
COMMAND=$1
shift

case $COMMAND in
    search)
        ORIGIN=$1
        DESTINATION=$2
        DATE=$3
        RETURN_DATE=$4
        
        if [[ -z "$ORIGIN" || -z "$DESTINATION" || -z "$DATE" ]]; then
            echo -e "${NEGATIVE}${BOLD}> ERROR: MISSING PARAMETERS${NC}"
            echo -e "${MUTED}Usage: ./skypulse.sh search [ORIGIN] [DEST] [DATE] [RETURN_DATE]${NC}"
            exit 1
        fi
        
        if [[ -n "$RETURN_DATE" ]]; then
            show_scanner "INITIALIZING INTERCEPTION: $ORIGIN ⇄ $DESTINATION (ROUND TRIP)"
            python3 core/search.py "$ORIGIN" "$DESTINATION" "$DATE" "$RETURN_DATE"
        else
            show_scanner "INITIALIZING INTERCEPTION: $ORIGIN → $DESTINATION"
            python3 core/search.py "$ORIGIN" "$DESTINATION" "$DATE"
        fi
        ;;

    
    alert)
        ORIGIN=$1
        DESTINATION=$2
        DATE=$3
        PRICE=$4
        
        if [[ -z "$ORIGIN" || -z "$DESTINATION" || -z "$DATE" || -z "$PRICE" ]]; then
            echo -e "${NEGATIVE}${BOLD}> ERROR: MISSING PARAMETERS${NC}"
            echo -e "${MUTED}Usage: ./skypulse.sh alert [ORIGIN] [DEST] [DATE] [MAX_PRICE]${NC}"
            exit 1
        fi
        
        if python3 core/alerts.py create "$ORIGIN" "$DESTINATION" "$DATE" "$PRICE"; then
            echo -e "${POSITIVE}${BOLD}> SUCCESS: ALERT REGISTERED IN THE CHAIN${NC}"
        else
            echo -e "${NEGATIVE}${BOLD}> ERROR: SYSTEM FAILURE DURING REGISTRATION${NC}"
        fi
        ;;
        
    check)
        show_scanner "SCANNING THE CHAIN FOR PRICE DROPS"
        python3 core/alerts.py check
        ;;

    currency)
        NEW_CURR=$1
        if [[ -z "$NEW_CURR" ]]; then
            echo -e "${NEGATIVE}${BOLD}> ERROR: CURRENCY REQUIRED${NC}"
            exit 1
        fi
        python3 -c "import sys; sys.path.append('core'); import session; session.set_currency('$NEW_CURR')"
        echo -e "${POSITIVE}${BOLD}> SESSION CURRENCY UPDATED: $NEW_CURR${NC}"
        ;;

    codes)
        QUERY=$1
        if [[ -z "$QUERY" ]]; then
            echo -e "${NEGATIVE}${BOLD}> ERROR: QUERY REQUIRED${NC}"
            exit 1
        fi
        python3 core/airports.py "$QUERY"
        ;;
        
    *)
        echo -e "\n${PRIMARY}${BOLD}> SYSTEM COMMANDS:${NC}"
        echo -e "  ${PRIMARY}[ SEARCH ]${NC}  [ORIGIN] [DEST] [DATE]       - Intercept flight data"
        echo -e "  ${PRIMARY}[ ALERT ]${NC}   [ORIGIN] [DEST] [DATE] [PRICE] - Watch for price drops"
        echo -e "  ${PRIMARY}[ CHECK ]${NC}                                 - Scan active alerts"
        echo -e "  ${PRIMARY}[ CODES ]${NC}   [QUERY]                        - Lookup station codes"
        echo -e "  ${PRIMARY}[ CURRENCY ]${NC} [CODE]                         - Set session currency"
        ;;
esac

# 3. Bottom Ticker (Static)
echo -e "${MUTED}─────────────────────────────────────────────────────────────────${NC}"
echo -e "${PRIMARY}${BOLD}LIVE · PRICE DROP GRU→LIS · NEW ALERT CREATED · SYSTEM SECURE ·${NC}"
