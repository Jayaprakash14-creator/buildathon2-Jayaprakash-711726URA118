"""Indicator / hazard logic. Pure logic (no drawing) so it is easy to test."""
from settings import BLINK_HALF_PERIOD

class IndicatorSystem:
    def __init__(self, half_period=BLINK_HALF_PERIOD):
        self.left = self.right = self.hazard = False
        self.half_period = half_period
        self._t = 0.0
        self._phase = False          # True = lamps lit during this half-cycle
        self.on_tick = None          # optional callback(phase) for the relay "tick" sound

    def _restart(self):
        self._t = 0.0                # a new selection always starts with a lit phase

    def toggle_left(self):
        self.left = not self.left
        if self.left:
            self.right = False       # opposite side is cancelled
        self._restart()

    def toggle_right(self):
        self.right = not self.right
        if self.right:
            self.left = False
        self._restart()

    def toggle_hazard(self):
        self.hazard = not self.hazard   # hazard lights both sides
        self._restart()

    @property
    def active(self):
        return self.left or self.right or self.hazard

    @property
    def left_lit(self):
        return (self.left or self.hazard) and self._phase

    @property
    def right_lit(self):
        return (self.right or self.hazard) and self._phase

    def update(self, dt):
        if not self.active:
            self._t, self._phase = 0.0, False
            return
        self._t += dt
        phase = int(self._t / self.half_period) % 2 == 0
        if phase != self._phase:
            self._phase = phase
            if self.on_tick:
                self.on_tick(phase)
