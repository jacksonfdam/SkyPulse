# SkyPulse CLI - Context & Instructions

SkyPulse is a futuristic, hacker-style terminal-based flight search and alert system. It is designed to aggregate multiple flight providers, monitor prices, and provide a polished Cyberpunk-style CLI experience.

## 🏗 Project Overview
- **Purpose:** Provide a lightweight, extensible, and automated flight search tool for developers and terminal enthusiasts.
- **Tech Stack:** Bash (CLI entry), Python 3.10+ (Core logic), SQLite (Persistence), and external APIs (Kiwi, Amadeus).
- **Core Philosophy:** Control, transparency, and a high-quality terminal UX.

## 🧠 Agent-Oriented Development
The project uses a specialized agent structure for documentation and responsibility mapping:
- **Architecture Agent (`agents/architecture.md`):** Defines project structure, modularization, and technology choices (Bash/Python/SQLite).
- **Provider Agent (`agents/provider-agent.md`):** Manages external API integrations (Kiwi, Amadeus), data normalization, and rate limiting.
- **Alert Agent (`agents/alert-agent.md`):** Handles price monitoring, persistence in SQLite, and future notification systems (Telegram, Email).
- **UI Agent (`agents/ui-agent.md`):** Responsible for the "Cyberpunk" aesthetic, including ASCII art, ANSI colors, and loading animations.

## 📁 Intended Project Structure
Based on the `README.md`, the project is planned to follow this structure:
- `skypulse.sh`: Main Bash entry point.
- `core/`: Python core logic (search, alerts, database).
- `core/providers/`: Specialized modules for different flight APIs.
- `data/`: Local SQLite storage (`skypulse.db`).
- `assets/`: UI assets like banners and ASCII art.

## 🛠 Building and Running
*Current Status: Planning & Documentation phase.*

### Planned Commands:
- **Install Dependencies:** `pip install -r requirements.txt`
- **Search Flights:** `./skypulse.sh search [ORIGIN] [DEST] [DATE]`
- **Create Alert:** `./skypulse.sh alert [ORIGIN] [DEST] [DATE] [MAX_PRICE]`
- **Check Alerts:** `./skypulse.sh check`
- **Lookup Codes:** `./skypulse.sh codes [CITY/COUNTRY/CODE]`
- **Set Currency:** `./skypulse.sh currency [USD/EUR/BRL/...]`

## ⌨️ Shell Integration
- **Autocomplete:** Source `skypulse_completion.sh` to enable TAB completion for airport codes and commands.
- **Usage:** `source skypulse_completion.sh`

## 📝 Development Conventions
- **Session Management:** Use `core/session.py` for per-session settings like currency.
- **Modular Providers:** New flight sources should be implemented as isolated modules in `core/providers/` inheriting from `FlightProvider`.
- **Airport Data:** The `data/airports.json` file serves as the local registry for autocomplete and lookups.
- **Interface Consistency:** Providers must follow the `search(origin, destination, date) -> List[Dict]` interface.
- **CLI vs Core:** Keep the UI/CLI layer (Bash) separate from the business logic and API handling (Python).
- **Aesthetics:** All output should be colorized and follow the project's terminal-centric design language.

