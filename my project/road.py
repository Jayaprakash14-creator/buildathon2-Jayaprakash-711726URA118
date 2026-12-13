"""Scrolling Indian-style road: asphalt, lane markings, guard rails, roadside trees."""
import random
import pygame
from settings import *

TILE = 256

class Road:
    def __init__(self):
        rng = random.Random(7)
        w = ROAD_RIGHT - ROAD_LEFT
        self.asphalt = pygame.Surface((w, TILE))        # pre-rendered speckled asphalt tile
        self.asphalt.fill(C_ASPHALT)
        for _ in range(900):
            g = rng.randint(46, 72)
            self.asphalt.set_at((rng.randrange(w), rng.randrange(TILE)), (g, g, g + 2))

    def draw(self, s, d):
        """d = distance travelled (px). Everything moves down the screen as d grows."""
        s.fill(C_GRASS)
        pygame.draw.rect(s, C_DIRT, (BARRIER_L, 0, BARRIER_R - BARRIER_L, HEIGHT))   # shoulders
        y = d % TILE - TILE
        while y < HEIGHT:
            s.blit(self.asphalt, (ROAD_LEFT, y))
            y += TILE
        # Edge lines (solid white) and centre median (double yellow)
        pygame.draw.rect(s, C_WHITE, (ROAD_LEFT + 6, 0, 4, HEIGHT))
        pygame.draw.rect(s, C_WHITE, (ROAD_RIGHT - 10, 0, 4, HEIGHT))
        for dx in (-5, 1):
            pygame.draw.rect(s, (235, 190, 40), (ROAD_MID + dx, 0, 4, HEIGHT))
        # Dashed lane dividers (45 px dash / 45 px gap)
        off = d % 90 - 90
        for lx in (ROAD_LEFT + LANE_W, ROAD_RIGHT - LANE_W):
            yy = off
            while yy < HEIGHT:
                pygame.draw.rect(s, C_WHITE, (lx - 2, yy, 4, 45))
                yy += 90
        # Guard rails with posts
        for bx in (BARRIER_L - 6, BARRIER_R):
            pygame.draw.rect(s, (170, 175, 182), (bx, 0, 6, HEIGHT))
            yy = d % 60 - 60
            while yy < HEIGHT:
                pygame.draw.rect(s, (110, 114, 120), (bx - 2, yy, 10, 6))
                yy += 60
        self._trees(s, d)

    def _trees(self, s, d):
        """Deterministic trees placed by a hash of the world row, so they never pop."""
        n0 = int((CAR_SCREEN_Y + d - HEIGHT - 60) // 140)
        for n in range(n0, n0 + HEIGHT // 140 + 3):
            y = CAR_SCREEN_Y + d - n * 140
            h = (n * 73856093) & 0xFFFF
            if h % 3:
                x = 30 + (h * 3) % 100
                pygame.draw.circle(s, (30, 90, 40), (x, y), 18 + h % 10)
                pygame.draw.circle(s, (46, 120, 56), (x - 4, y - 4), 11 + h % 6)
            h2 = (n * 19349663) & 0xFFFF
            if h2 % 3:
                x = 670 + (h2 * 7) % 100
                pygame.draw.circle(s, (30, 90, 40), (x, y), 18 + h2 % 10)
                pygame.draw.circle(s, (46, 120, 56), (x - 4, y - 4), 11 + h2 % 6)
