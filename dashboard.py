"""Right-hand dashboard panel: gauge, gear, indicators, status and fuel."""
import math
import pygame
from settings import *
from assets import text

class Dashboard:
    def draw(self, s, car, night):
        pygame.draw.rect(s, C_PANEL, (PLAY_W, 0, PANEL_W, HEIGHT))
        pygame.draw.line(s, (50, 55, 66), (PLAY_W, 0), (PLAY_W, HEIGHT), 2)
        cx = PLAY_W + PANEL_W // 2
        text(s, "DRIVESMART", 22, C_WHITE, (cx, 14), True, "midtop")
        self._gauge(s, cx, 150, 88, abs(car.speed))
        self._gears(s, cx, 290, car.gear)
        self._indicator_row(s, cx, 365, car.indicators)
        ind = car.indicators
        mode = "HAZARD" if ind.hazard else "LEFT" if ind.left else "RIGHT" if ind.right else "OFF"
        rows = [("Indicator", mode, C_AMBER if mode != "OFF" else C_DIM),
                ("Hazard", "ON" if ind.hazard else "OFF", C_RED if ind.hazard else C_DIM),
                ("Headlights", "ON" if car.headlights else "OFF", C_GREEN if car.headlights else C_DIM),
                ("Time", "Night" if night else "Day", C_WHITE),
                ("Collisions", car.collisions, C_WHITE)]
        for i, (k, v, c) in enumerate(rows):
            y = 415 + i * 28
            text(s, k, 17, (170, 175, 186), (PLAY_W + 16, y))
            text(s, v, 17, c, (WIDTH - 16, y), True, "topright")
        self._fuel(s, car.fuel)
        for i, line in enumerate(("Q / E  indicators   H  hazard", "L  lights   N  day/night",
                                  "P  pause   Esc  menu")):
            text(s, line, 14, (120, 125, 138), (cx, 640 + i * 20), anchor="midtop")

    def _gauge(self, s, cx, cy, r, speed):
        pygame.draw.circle(s, (12, 14, 20), (cx, cy), r + 8)
        pygame.draw.circle(s, (70, 76, 90), (cx, cy), r + 8, 3)
        for v in range(0, 141, 10):
            a = math.radians(225 - 270 * v / 140)
            major = v % 20 == 0
            p1 = (cx + math.cos(a) * (r - 4), cy - math.sin(a) * (r - 4))
            p2 = (cx + math.cos(a) * (r - (16 if major else 10)), cy - math.sin(a) * (r - (16 if major else 10)))
            pygame.draw.line(s, C_RED if v >= 100 else C_WHITE, p1, p2, 3 if major else 1)
            if major:
                text(s, v, 12, C_WHITE, (cx + math.cos(a) * (r - 30), cy - math.sin(a) * (r - 30)), anchor="center")
        a = math.radians(225 - 270 * min(speed, 140) / 140)
        pygame.draw.line(s, C_RED, (cx, cy), (cx + math.cos(a) * (r - 14), cy - math.sin(a) * (r - 14)), 3)
        pygame.draw.circle(s, (60, 64, 76), (cx, cy), 7)
        text(s, int(round(speed)), 30, C_WHITE, (cx, cy + 40), True, "center")
        text(s, "km/h", 14, (150, 155, 168), (cx, cy + 64), anchor="center")

    def _gears(self, s, cx, y, gear):
        text(s, "GEAR", 13, (130, 135, 148), (cx, y - 18), anchor="midtop")
        for i, g in enumerate("PRND"):
            r = pygame.Rect(cx - 88 + i * 46, y, 40, 40)
            on = g == gear
            pygame.draw.rect(s, (C_RED if g == "R" else C_GREEN) if on else (34, 38, 48), r, border_radius=6)
            text(s, g, 22, (10, 10, 10) if on else C_DIM, r.center, True, "center")

    def _indicator_row(self, s, cx, y, ind):
        def arrow(x, d, lit):
            pts = [(0, 0), (18, -14), (18, -6), (40, -6), (40, 6), (18, 6), (18, 14)]
            pygame.draw.polygon(s, C_AMBER if lit else (60, 50, 20),
                                [(x - d * (px - 20), y + py) for px, py in pts])
        arrow(cx - 62, 1, ind.left_lit)
        arrow(cx + 62, -1, ind.right_lit)
        lit = ind.hazard and ind.left_lit
        tri = [(cx, y - 17), (cx - 19, y + 14), (cx + 19, y + 14)]
        pygame.draw.polygon(s, C_RED if lit else (70, 30, 30), tri, 4)

    def _fuel(self, s, fuel):
        x, y, w = PLAY_W + 16, 575, PANEL_W - 32
        text(s, "FUEL", 14, (170, 175, 186), (x, y - 20))
        text(s, f"{fuel:.0f}%", 14, C_WHITE, (x + w, y - 20), anchor="topright")
        pygame.draw.rect(s, (34, 38, 48), (x, y, w, 16), border_radius=4)
        col = C_RED if fuel < 15 else C_AMBER if fuel < 35 else C_GREEN
        pygame.draw.rect(s, col, (x, y, int(w * fuel / 100), 16), border_radius=4)
