"""Korean banchan planner: kimchi batch math and table quantities.

Food-safety note: this is a planning aid only. Keep jars clean, keep the
kimchi submerged, refrigerate after the room-temperature window and discard
any batch with mold, slime or off smells.
"""


def demo_input():
    return {"cabbage_kg": 2, "salt_pct": 2.5, "ferment_days": 3,
            "room_temp_c": 20, "people": 4, "banchan_count": 5}


def _r1(v):
    return round(float(v) + 1e-9, 1)


def room_window_days(temp_c):
    """Suggested max days at room temperature before refrigerating."""
    if temp_c <= 10:
        return 7
    if temp_c <= 18:
        return 4
    if temp_c <= 24:
        return 2
    return 1


def plan(inp):
    kg = float(inp["cabbage_kg"])
    salt_pct = float(inp["salt_pct"])
    days = float(inp["ferment_days"])
    temp = float(inp["room_temp_c"])
    people = float(inp["people"])
    bowls = float(inp["banchan_count"])
    if not 0 < kg <= 50:
        raise ValueError("cabbage_kg must be in (0, 50]")
    if not 0 < salt_pct <= 10:
        raise ValueError("salt_pct must be in (0, 10]")
    if not 0 <= days <= 60:
        raise ValueError("ferment_days must be in [0, 60]")
    if not -5 <= temp <= 45:
        raise ValueError("room_temp_c must be in [-5, 45]")
    if not 1 <= people <= 100:
        raise ValueError("people must be in [1, 100]")
    if not 0 <= bowls <= 30:
        raise ValueError("banchan_count must be in [0, 30]")
    window = room_window_days(temp)
    warnings = []
    if salt_pct < 2:
        warnings.append("salt_low")
    if salt_pct > 3.5:
        warnings.append("salt_high")
    if temp > 26:
        warnings.append("warm_room")
    if days > window:
        warnings.append("long_room")
    warnings.append("food_safety")
    return {
        "cabbage_kg": kg,
        "salt_g": _r1(kg * 1000 * salt_pct / 100),
        "brine_water_ml": _r1(kg * 500),
        "gochugaru_g": _r1(kg * 60),
        "garlic_g": _r1(kg * 30),
        "ginger_g": _r1(kg * 10),
        "fish_sauce_ml": _r1(kg * 40),
        "rice_flour_g": _r1(kg * 15),
        "sugar_g": _r1(kg * 12),
        "room_window_days": window,
        "banchan_total_g": _r1(people * bowls * 60),
        "rice_dry_g": _r1(people * 90),
        "warnings": warnings,
    }
