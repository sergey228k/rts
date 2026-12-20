def calc_damage(base_dmg, pierce, target_armor):
    if target_armor <= 0:
        return base_dmg
    if pierce >= target_armor:
        return base_dmg
    ratio = max(0.1, pierce / target_armor)
    return base_dmg * ratio