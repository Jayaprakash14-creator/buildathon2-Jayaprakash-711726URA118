"""Free-drive scene: ties road, car and dashboard together."""
import pygame
from settings import *
from assets import text
from road import Road
from car import PlayerCar
from dashboard import Dashboard

class GameScene:
    def __init__(self):
        self.road, self.car, self.dash = Road(), PlayerCar(), Dashboard()
        self.world = pygame.Surface((PLAY_W, HEIGHT))
        self.dark = pygame.Surface((PLAY_W, HEIGHT), pygame.SRCALPHA)
        self.night = self.paused = False

    def handle_event(self, e):
        if e.type == pygame.KEYDOWN:               # KEYDOWN fires once per press -> no repeat toggling
            if e.key == pygame.K_ESCAPE: return "menu"
            if e.key == pygame.K_p: self.paused = not self.paused
            elif e.key == pygame.K_n: self.night = not self.night
            elif not self.paused: self.car.handle_key(e.key)

    def update(self, dt):
        if not self.paused:
            self.car.update(dt, pygame.key.get_pressed())

    def draw(self, screen):
        w = self.world
        self.road.draw(w, self.car.distance)
        if self.night:
            self.dark.fill((5, 8, 25, 170))
            self.car.cut_beams(self.dark)
            w.blit(self.dark, (0, 0))
        self.car.draw(w, self.night)               # drawn after the overlay: lamps stay bright
        if self.car.hit_timer > 0:
            flash = pygame.Surface((PLAY_W, HEIGHT), pygame.SRCALPHA)
            flash.fill((255, 0, 0, int(90 * self.car.hit_timer / 0.6)))
            w.blit(flash, (0, 0))
        if self.car.fuel <= 0:
            text(w, "OUT OF FUEL", 34, C_RED, (PLAY_W // 2, 90), True, "center")
        if self.paused:
            text(w, "PAUSED", 48, C_WHITE, (PLAY_W // 2, HEIGHT // 2), True, "center")
        screen.blit(w, (0, 0))
        self.dash.draw(screen, self.car, self.night)
