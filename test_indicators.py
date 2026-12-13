"""Run: python test_indicators.py  (pure logic, no window needed)"""
from indicators import IndicatorSystem

def test_all():
    i = IndicatorSystem(0.3)
    i.toggle_left(); i.toggle_right()
    assert i.right and not i.left, "right must cancel left"
    i.toggle_hazard(); i.update(0.01)
    assert i.left_lit and i.right_lit, "hazard lights both sides"
    i.update(0.3); assert not i.left_lit, "must blink off"
    i.update(0.3); assert i.left_lit, "must blink on again"
    i.toggle_hazard(); i.toggle_right(); assert not i.active
    print("indicator tests passed")

if __name__ == "__main__":
    test_all()
