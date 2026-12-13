"""Player car: physics, gearbox, fuel, lights and (placeholder) graphics."""
import array, math
import pygame
from settings import *
from indicators import IndicatorSystem

def _click(freq, vol):
    """Tiny synthesized relay 'tick' for the indicator."""
    n = int(22050 * 0.015)
    buf = array.array("h", [int(vol * math.sin(i * freq) * (1 - i / n)) for i in range(n)])
    return pygame.mixer.Sound(buffer=buf.tobytes())

class PlayerCar:
    W, H = 52, 100

    def __init__(self):
        self.x = ROAD_LEFT + LANE_W / 2          # start in the left-most lane
        self.distance = 0.0                      # world scroll position (px)
        self.speed = 0.0                         # km/h, negative = reversing
        self.heading = 0.0                       # degrees, + = nose to the right
        self.gear = "P"
        self.fuel = 100.0
        self.headlights = False
        self.braking = False
        self.collisions = 0
        self.hit_timer = 0.0
        self._rev_timer = self._idle = 0.0
        self.indicators = IndicatorSystem()
        self._body = self._build_body()
        self._on = self._off = None
        try:
            self._on, self._off = _click(0.9, 9000), _click(0.6, 5000)
        except (pygame.error, ValueError):
            pass                                  # no audio device: stay silent
        self.indicators.on_tick = self._tick

    def _tick(self, phase):
        snd = self._on if phase else self._off
        if snd:
            snd.play()

    @property
    def rect(self):
        """Axis-aligned hit box (used later for vehicle/pedestrian collisions)."""
        return pygame.Rect(self.x - self.W / 2, CAR_SCREEN_Y - self.H / 2, self.W, self.H)

    # ---------- input (event based: no repeat while a key is held) ----------
    def handle_key(self, key):
        if key == pygame.K_q:   self.indicators.toggle_left()
        elif key == pygame.K_e: self.indicators.toggle_right()
        elif key == pygame.K_h: self.indicators.toggle_hazard()
        elif key == pygame.K_l: self.headlights = not self.headlights

    # ---------- physics ----------
    def update(self, dt, keys):
        up = keys[pygame.K_UP] or keys[pygame.K_w]
        down = keys[pygame.K_DOWN] or keys[pygame.K_s]
        steer = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.indicators.update(dt)
        self.hit_timer = max(0.0, self.hit_timer - dt)
        fuel_ok = self.fuel > 0
        v, self.braking = self.speed, False

        # Reverse needs the brake held ~0.6 s once stopped (prevents accidental reversing)
        if abs(v) < 0.3 and down and not up:
            self._rev_timer += dt
            if self._rev_timer > 0.6 and fuel_ok:
                self.gear = "R"
        else:
            self._rev_timer = 0.0
        if not fuel_ok:
            self.gear = "N"                       # engine dead: coasting
        elif up and self.gear in ("P", "N") and v > -0.3:
            self.gear = "D"

        if self.gear == "D":
            if up and v < MAX_SPEED:
                v += (ACCEL * (1 - v / MAX_SPEED) + 1.5) * dt   # strong pull, tapering off
            elif not up:
                v -= COAST * dt                                  # engine braking
            if down:
                v -= BRAKE * dt
                self.braking = True
            v = max(v, 0.0)
        elif self.gear == "R":                    # in reverse: S = throttle, W = brake
            if down:   v -= REV_ACCEL * dt
            elif up:   v += BRAKE * dt; self.braking = True
            else:      v += COAST * dt
            v = max(v, -MAX_REVERSE)
            if v >= 0:
                v = 0.0
                if up: self.gear = "D"
        else:                                      # P / N: roll to a stop
            v = max(0.0, v - COAST * 2 * dt) if v > 0 else min(0.0, v + COAST * 2 * dt)

        if abs(v) < 0.3 and not up and not down:   # parked automatically after 2 s idle
            self._idle += dt
            if self._idle > 2 and fuel_ok: self.gear = "P"
        else:
            self._idle = 0.0
        if self.x < ROAD_LEFT - 6 or self.x > ROAD_RIGHT + 6:    # shoulder drag
            if v > 45: v -= 30 * dt
        if self.gear in ("D", "R") and fuel_ok:
            self.fuel = max(0.0, self.fuel - (0.01 + 0.06 * abs(v) / MAX_SPEED) * dt)
        self.speed = v

        # Steering: heading follows input, scaled by speed (no steering at standstill)
        target = steer * MAX_HEADING * min(1.0, abs(v) / 25)
        self.heading += (target - self.heading) * min(1.0, 8 * dt)
        rad, px = math.radians(self.heading), v * PX_PER_KMH
        self.x += math.sin(rad) * px * dt
        self.distance += math.cos(rad) * px * dt

        # Guard-rail collision
        lo, hi = BARRIER_L + self.W / 2 + 4, BARRIER_R - self.W / 2 - 4
        if self.x < lo or self.x > hi:
            self.x = min(max(self.x, lo), hi)
            if abs(self.speed) > 5 and self.hit_timer == 0:
                self.collisions += 1
                self.hit_timer = 0.6
            self.speed *= 0.3
            self.heading = 0.0

    # ---------- drawing (placeholder vector art; replace with sprites later) ----------
    def _build_body(self):
        s = pygame.Surface((70, 100), pygame.SRCALPHA)
        for wx, wy in ((6, 14), (59, 14), (6, 68), (59, 68)):
            pygame.draw.rect(s, (15, 15, 18), (wx, wy, 5, 18), border_radius=2)       # wheels
        pygame.draw.rect(s, (228, 230, 235), (9, 0, 52, 100), border_radius=14)       # body
        pygame.draw.rect(s, (70, 70, 80), (9, 0, 52, 100), 2, border_radius=14)
        pygame.draw.rect(s, (38, 58, 80), (15, 24, 40, 16), border_radius=4)          # windscreen
        pygame.draw.rect(s, (205, 208, 215), (15, 40, 40, 26))                        # roof
        pygame.draw.rect(s, (38, 58, 80), (15, 66, 40, 12), border_radius=4)          # rear glass
        pygame.draw.ellipse(s, (200, 202, 208), (3, 28, 9, 11))                       # mirrors
        pygame.draw.ellipse(s, (200, 202, 208), (58, 28, 9, 11))
        return s

    def cut_beams(self, dark):
        """Punch headlight cones into the night-darkness overlay."""
        if not self.headlights:
            return
        h = math.radians(self.heading)
        d, p = (math.sin(h), -math.cos(h)), (math.cos(h), math.sin(h))
        for off in (-13, 13):
            sx = self.x + d[0] * 48 + p[0] * off
            sy = CAR_SCREEN_Y + d[1] * 48 + p[1] * off
            for length, width, alpha in ((340, 75, 80), (260, 55, 45), (170, 34, 15)):
                ex, ey = sx + d[0] * length, sy + d[1] * length
                pts = [(sx - p[0] * 4, sy - p[1] * 4), (sx + p[0] * 4, sy + p[1] * 4),
                       (ex + p[0] * width, ey + p[1] * width), (ex - p[0] * width, ey - p[1] * width)]
                pygame.draw.polygon(dark, (5, 8, 25, alpha), pts)

    def draw(self, surf, night):
        layer = pygame.Surface((160, 200), pygame.SRCALPHA)
        glow = pygame.Surface((160, 200), pygame.SRCALPHA)
        ox, oy = 80 - 35, 100 - 50                       # body top-left inside the layer
        layer.blit(self._body, (ox, oy))
        ind = self.indicators

        def lamp(pos, size, on, off, lit, radius=0):
            r = pygame.Rect(0, 0, *size)
            r.center = (ox + pos[0], oy + pos[1])
            pygame.draw.rect(layer, on if lit else off, r, border_radius=2)
            if lit and radius:
                a = 150 if night else 105                 # glow stays visible in daylight
                for rr, aa in ((radius, a // 3), (radius * 0.65, a // 2), (radius * 0.4, a)):
                    pygame.draw.circle(glow, (*on, int(aa)), r.center, int(rr))

        hl_on, hl_off = (255, 250, 200), (190, 190, 180)
        for x in (26, 44):                                # headlights
            lamp((x, 4), (10, 5), hl_on, hl_off, self.headlights, 14 if night else 0)
        for x in (26, 44):                                # brake lights
            lamp((x, 96), (10, 5), (255, 40, 40), (110, 20, 20), self.braking, 16)
        amber_off = (120, 70, 0)
        lamp((14, 5), (9, 6), C_AMBER, amber_off, ind.left_lit, 22)     # front-left
        lamp((14, 95), (9, 6), C_AMBER, amber_off, ind.left_lit, 22)    # rear-left
        lamp((56, 5), (9, 6), C_AMBER, amber_off, ind.right_lit, 22)    # front-right
        lamp((56, 95), (9, 6), C_AMBER, amber_off, ind.right_lit, 22)   # rear-right
        layer.blit(glow, (0, 0))
        rot = pygame.transform.rotate(layer, -self.heading)
        surf.blit(rot, rot.get_rect(center=(self.x, CAR_SCREEN_Y)))
