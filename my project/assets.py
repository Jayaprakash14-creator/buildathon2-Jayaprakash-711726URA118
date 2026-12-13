"""Font cache and small text-drawing helper."""
import pygame
_cache = {}

def font(size, bold=False):
    key = (size, bold)
    if key not in _cache:   # Segoe UI ships with Windows 11; others are fallbacks
        _cache[key] = pygame.font.SysFont("segoeui,arial,dejavusans", size, bold=bold)
    return _cache[key]

def text(surf, s, size, color, pos, bold=False, anchor="topleft"):
    img = font(size, bold).render(str(s), True, color)
    rect = img.get_rect(**{anchor: pos})
    surf.blit(img, rect)
    return rect
