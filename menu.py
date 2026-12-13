"""Main menu and controls screen."""
import pygame
from settings import *
from assets import text

def _background(s, t):
    s.fill((16, 19, 28))
    pygame.draw.rect(s, C_ASPHALT, (WIDTH // 2 - 150, 0, 300, HEIGHT))
    for y in range(-80, HEIGHT, 80):
        pygame.draw.rect(s, C_WHITE, (WIDTH // 2 - 3, y + int(t * 120) % 80, 6, 40))

class MenuScene:
    ITEMS = [("Free Drive", "game", True), ("Missions  (coming soon)", None, False),
             ("Controls", "controls", True), ("Quit", "quit", True)]

    def __init__(self):
        self.sel, self.t, self.rects = 0, 0.0, []

    def _move(self, d):
        for _ in self.ITEMS:
            self.sel = (self.sel + d) % len(self.ITEMS)
            if self.ITEMS[self.sel][2]: return

    def handle_event(self, e):
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_UP, pygame.K_w): self._move(-1)
            elif e.key in (pygame.K_DOWN, pygame.K_s): self._move(1)
            elif e.key in (pygame.K_RETURN, pygame.K_SPACE): return self.ITEMS[self.sel][1]
            elif e.key == pygame.K_ESCAPE: return "quit"
        elif e.type == pygame.MOUSEMOTION:
            for i, r in enumerate(self.rects):
                if r.collidepoint(e.pos) and self.ITEMS[i][2]: self.sel = i
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.rects and self.rects[self.sel].collidepoint(e.pos):
                return self.ITEMS[self.sel][1]

    def update(self, dt): self.t += dt

    def draw(self, s):
        _background(s, self.t)
        text(s, "DriveSmart", 64, C_WHITE, (WIDTH // 2, 90), True, "midtop")
        text(s, "Indian Driving Learning Simulator", 22, C_AMBER, (WIDTH // 2, 170), anchor="midtop")
        self.rects = []
        for i, (label, _, ok) in enumerate(self.ITEMS):
            r = pygame.Rect(0, 0, 360, 56); r.center = (WIDTH // 2, 300 + i * 76)
            self.rects.append(r)
            on = i == self.sel
            pygame.draw.rect(s, C_AMBER if on else (34, 38, 48), r, border_radius=10)
            text(s, label, 26, (10, 10, 10) if on else C_WHITE if ok else C_DIM, r.center, True, "center")
        text(s, "Up/Down + Enter, or use the mouse", 15, (130, 135, 148), (WIDTH // 2, HEIGHT - 30), anchor="midtop")

class ControlsScene:
    KEYS = [("W / Up", "Accelerate"), ("S / Down", "Brake (hold ~0.6 s when stopped for Reverse)"),
            ("A / Left", "Steer left"), ("D / Right", "Steer right"),
            ("Q", "Left indicator on/off"), ("E", "Right indicator on/off"),
            ("H", "Hazard lights on/off"), ("L", "Headlights on/off"),
            ("N", "Toggle day / night"), ("P", "Pause"), ("Esc", "Back to menu")]

    def handle_event(self, e):
        if e.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN): return "menu"
    def update(self, dt): pass

    def draw(self, s):
        _background(s, 0)
        panel = pygame.Surface((640, 560), pygame.SRCALPHA); panel.fill((16, 19, 28, 235))
        s.blit(panel, (WIDTH // 2 - 320, 70))
        text(s, "Controls", 40, C_WHITE, (WIDTH // 2, 90), True, "midtop")
        for i, (k, d) in enumerate(self.KEYS):
            y = 160 + i * 38
            text(s, k, 22, C_AMBER, (WIDTH // 2 - 290, y), True)
            text(s, d, 20, C_WHITE, (WIDTH // 2 - 130, y + 2))
        text(s, "Press any key to return", 16, (130, 135, 148), (WIDTH // 2, 600), anchor="midtop")
