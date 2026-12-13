"""DriveSmart entry point: window + scene switching."""
import sys
import pygame
from settings import *
from menu import MenuScene, ControlsScene
from game import GameScene

SCENES = {"menu": MenuScene, "controls": ControlsScene, "game": GameScene}

def main():
    pygame.mixer.pre_init(22050, -16, 1, 256)
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("DriveSmart - Indian Driving Learning Simulator")
    clock, scene = pygame.time.Clock(), MenuScene()
    while True:
        dt = min(clock.tick(FPS) / 1000, 0.05)      # clamp so lag spikes can't teleport the car
        for e in pygame.event.get():
            nxt = "quit" if e.type == pygame.QUIT else scene.handle_event(e)
            if nxt == "quit":
                pygame.quit(); sys.exit()
            if nxt in SCENES:
                scene = SCENES[nxt]()
        scene.update(dt)
        scene.draw(screen)
        pygame.display.flip()

if __name__ == "__main__":
    main()
