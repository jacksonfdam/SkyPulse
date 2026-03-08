# 🖥 SkyPulse Terminal UI Style Guide  
_Inspired by World Monitor cyber‑intelligence dashboard_

---

# 1. Core Visual Identity

## Theme

Cyber intelligence terminal.  
Feels like a live monitoring system.

Not playful. Not soft.  
Data‑dense. Structured. Tactical.

---

# 2. Color System

Use a **restricted palette**.

## Background

```
Primary background: #000000
Overlay grid: dark green (#001a00)
```

In terminal terms:

```python
BACKGROUND = "black"
```

---

## Primary Accent (Neon Green)

Used for:
- Borders
- Headers
- Active tabs
- Progress bars
- Buttons
- Timeline lines

```python
PRIMARY = "#00ff88"
```

Fallback ANSI:
- bright_green

---

## Muted Text

Used for:
- Descriptions
- Secondary labels
- Timestamps

```python
MUTED = "#4aff99"
```

Fallback:
- green

---

## Positive Values

```python
POSITIVE = "#00ff66"
```

---

## Negative Values

```python
NEGATIVE = "#ff4d4d"
```

---

# 3. Typography Rules

## Font Style

- Monospace only
- Uppercase for:
  - Section titles
  - Buttons
  - Badges

---

## Prefix Style

All major headers start with:

```
>
```

Example:

```
> LIVE FLIGHT MONITOR
> PRICE ALERTS
> SEARCH RESULTS
```

---

# 4. Layout Structure

## Global Layout

Top navigation bar:
```
[ THE MAP ]   [ THE CHAIN ]
```

Below that:
- Either timeline mode
- Or panel dashboard mode

Bottom:
- Horizontal ticker

---

# 5. Mode 1 – Timeline View (Flight Events)

This replaces "news feed" with:

- Flight updates
- Alerts
- Price drops
- System events

---

## Timeline Structure

Left side vertical line:

```
│
●
│
●
│
```

In `rich`:

- Use a vertical box drawing character `│`
- Use green circles `●` for event markers

---

## Event Block Format

```
[ GRU → LIS ]   TAP AIR   [ALERT]         ~3m ago
Mar 8, evening

Price dropped to R$ 2289. Direct flight.
──────────────────────────────────────────
```

---

## Event Rules

- Route inside green bordered capsule
- Status badge uppercase
- Timestamp right aligned
- Separator line after each event

---

## Badge Styles

ALERT:
- Bright green border
- Uppercase

CRITICAL:
- Red border
- Uppercase

INFO:
- Muted green

---

# 6. Mode 2 – Dashboard Panels

Panels float like system windows.

Each panel:

```
┌──────────────────────────────┐
│ ● STOCKS        —  □   ×     │
├──────────────────────────────┤
│                              │
│                              │
└──────────────────────────────┘
```

---

## Panel Rules

- Thin green border
- Title uppercase
- Window controls simulated:
  - ● (active)
  - — (minimize)
  - □ (expand)
  - × (close)

Do not round corners.

---

# 7. Tabs

Tabs appear inline:

```
SECTORS | MOVERS | EXCHANGES | DEFENSE
```

Rules:

- Active tab = bright green
- Inactive = muted green
- No background fill
- No rounded pills

---

# 8. Data Tables

Format rows like:

```
Energy           +0.16%     ███
Technology       -2.06%     █████████
```

Rules:

- Percentage colored:
  - Green if positive
  - Red if negative
- Bar length proportional
- Bars use block characters:
  - █
  - ▓
  - ░ (optional for background)

---

# 9. Progress Bars (Probability / Price Confidence)

Format:

```
98%  ██████████████████████████
```

Rules:

- Thin horizontal bar
- Bright green fill
- Dark background track
- No rounded edges

---

# 10. Bottom Ticker

Single-line scrolling text:

```
PRICE DROP GRU→LIS  - TAP R$2289  ·  NEW ALERT CREATED  ·  SYSTEM ONLINE
```

Rules:

- Uppercase
- Continuous scroll
- Separated by dot or mid dot
- Thin top border line

---

# 11. Buttons

Style:

```
[ SEARCH ]
[ CREATE ALERT ]
```

Rules:

- Green border
- Transparent interior
- Uppercase
- Active state brighter

---

# 12. Grid Background (Optional Advanced)

Simulate faint grid with:

- Repeated dotted pattern
- Or subtle horizontal separators

In textual:
- Use background pattern widget
- Or low-opacity ASCII grid

Keep it subtle.

---

# 13. Spacing Rules

- Tight vertical spacing
- Compact data density
- Clear separators between blocks
- No large padding blocks

Feels like Bloomberg terminal.

---

# 14. Rich Implementation Example

Example header:

```python
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

header = Text("> SKY PULSE MONITOR", style="bold #00ff88")

panel = Panel(
    "SYSTEM ONLINE",
    border_style="#00ff88",
    title=header,
    padding=(1, 2)
)

console.print(panel)
```

---

# 15. Design Principles

✅ Minimal color palette  
✅ Sharp lines  
✅ No rounded UI  
✅ Data first  
✅ Structured layout  
✅ Uppercase sections  
✅ Monospace everywhere  

Avoid:
- Emojis
- Soft UI
- Gradients
- Shadows
- Over-animation

---

# 16. Mood Checklist

When done, UI should feel:

- Tactical
- Live
- Controlled
- Precise
- Slightly intimidating
- Like a command center

Not like:
- A consumer app
- A SaaS dashboard
- A playful CLI
