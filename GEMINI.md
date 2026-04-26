# Gemini Project Context: cool-first-game

## Project Overview
A MicroPython-based game developed for the **Pimoroni Tufty 2350** (RP2350).

## Hardware & Environment
- **Platform:** Pimoroni Tufty 2350 (RP2350)
- **OS/Firmware:** Badgeware OS (Pre-installed Pimoroni firmware)
- **Display:** 2.8" IPS LCD. Note: Badgeware OS treats the internal resolution as 160x120 and automatically pixel-doubles it to 320x240 for a retro aesthetic.
- **Language:** MicroPython

## Engineering Standards
- **Entry Point:** `main.py` is the primary execution script.
- **Graphics & API:** Do NOT use `picographics`. The Badgeware OS automatically exposes global variables: `screen`, `color`, `io`, and `shape`.
  - Example: `screen.pen = color.rgb(0, 0, 255); screen.clear()`
- **Game Loop:** Do not use a manual `while True:` loop. Define an `update()` function that returns `None` (to keep running) and pass it to `from badgeware import run; run(update)`.
- **Performance:** RP2350 has 8MB PSRAM, offering more breathing room than the older 2040, but still prioritize efficient object allocation in the game loop.

## Development Workflow
- **Environment:** A local Python virtual environment (`.venv`) is used to manage tooling dependencies.
- **Tooling:** Use `mpremote` (installed in the `.venv`) for device communication.
- **Deployment Command:** `source .venv/bin/activate && mpremote connect /dev/ttyACM0 cp main.py :main.py && mpremote soft-reset`
- **Testing:** Hardware-only (Tufty 2350 via `/dev/ttyACM0`).
- **Assets:** None currently planned; prioritize procedural graphics using Badgeware primitives.
