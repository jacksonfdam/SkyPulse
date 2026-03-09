# ✈ SkyPulse CLI

A futuristic terminal-based flight search and alert system.

SkyPulse is a hacker-style Bash + Python CLI tool that searches for flight deals, syncs multiple sources, and monitors prices — all directly from your terminal.

Built as a hobby project. Designed to look cool. Meant to be useful.

---

## 🚀 Features

- Search flights by origin, destination and date
- Aggregate multiple providers (extensible)
- Create price alerts
- Local storage with SQLite
- Cyberpunk-style terminal UI
- ASCII art header
- Colorized output
- Designed for automation (cron-friendly)

---

## 🧠 Philosophy

SkyPulse is not trying to replace Skyscanner or Google Flights.

It's for:
- Developers
- Terminal lovers
- Automation nerds
- People who prefer CLI over browser tabs

The goal is control, transparency and fun.

---

## 🏗 Architecture

```
Bash CLI
   ↓
Python Core
   ↓
Provider Modules (Amadeus / Kiwi / etc)
   ↓
SQLite Database
```

---

## 📦 Project Structure

```
skypulse/
│
├── skypulse.sh
├── core/
│   ├── search.py
│   ├── alerts.py
│   ├── database.py
│   └── providers/
│       ├── kiwi.py
│       ├── amadeus.py
│
├── data/
│   └── skypulse.db
│
└── assets/
    └── banner.txt
```

---

## ⚙ Requirements

- Bash
- Python 3.10+
- pip
- jq (optional but recommended)
- figlet (for ASCII art)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 API Setup

Currently supports:

- Kiwi Tequila API
- Amadeus API (optional)

Create a `.env` file:

```
KIWI_API_KEY=your_key_here
AMADEUS_API_KEY=your_key_here
AMADEUS_API_SECRET=your_secret_here
```

---

## 🛠 Usage

### Search flights

```bash
./skypulse.sh search GRU LIS 15/04/2026
```

### Create alert

```bash
./skypulse.sh alert GRU LIS 15/04/2026 2500
```

### Check alerts manually

```bash
./skypulse.sh check
```

---

## ⏱ Automation

You can run alerts every 6 hours using cron:

```
0 */6 * * * /path/to/skypulse/check_alerts.sh
```

---

## 🎨 Example Output

```
> Searching flights GRU → LIS (15/04/2026)

[✓] TAP       R$ 2340   10h45m   1 stop
[✓] Lufthansa R$ 2412   14h10m   2 stops
[✓] Iberia    R$ 2289   12h30m   1 stop
```

---

## 🧪 Roadmap

- [ ] Multi-date search
- [ ] Historical price tracking
- [ ] ASCII price graphs
- [ ] Interactive TUI mode
- [ ] Telegram notifications
- [ ] Docker support
- [ ] Plugin provider system

---

## 🤝 Contributing

Pull requests are welcome.

This is a hobby project, but feel free to improve:
- performance
- UI
- provider integrations
- alert systems

---

## 📜 License

MIT License

Copyright (c) 2026 SkyPulse Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

## 👨‍💻 Author

Built for fun, automation and terminal supremacy.