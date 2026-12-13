# DriveSmart – Indian Driving Learning Simulator
**Current build: Stages 1–5** (menu, road, player car, controls, dashboard, indicators).

## Run (Windows 11)
1. Install Python 3.10+ from python.org (tick "Add Python to PATH").
2. Open PowerShell in this folder and run:
   ```
   py -m pip install -r requirements.txt
   py main.py
   ```
3. Optional logic test: `py test_indicators.py`

## Controls
W/Up accelerate · S/Down brake (hold when stopped to reverse) · A/D or Left/Right steer
Q left indicator · E right indicator · H hazard · L headlights · N day/night · P pause · Esc menu

## Modules
| File | Purpose |
|---|---|
| `main.py` | window, game loop, scene switching |
| `settings.py` | all tunable constants |
| `menu.py` | main menu, controls screen |
| `game.py` | free-drive scene, day/night overlay |
| `road.py` | scrolling road, markings, rails, trees |
| `car.py` | physics, gearbox (P/R/N/D), fuel, lights, drawing |
| `indicators.py` | indicator/hazard logic (pure, tested) |
| `dashboard.py` | speedometer, gear, indicators, fuel panel |

## Roadmap
Stage 6 signals & signs → 7 traffic & pedestrians → 8 violations/police → 9 fines & prison → 10 exams & reports.
