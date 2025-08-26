import random

def generate_city(params, tileset_tags, width=20, height=20):
    def pick(tag): return [int(i) for i, t in tileset_tags.items() if t == tag]
    sol = random.choice(pick("Sol") or [0])
    route = random.choice(pick("Sol") or [0])
    maison = random.choice(pick("Maison") or [0])
    centre = random.choice(pick("Maison") or [0])
    boutique = random.choice(pick("Maison") or [0])

    map_data = [[sol for _ in range(width)] for _ in range(height)]
    for y in range(height):
        map_data[y][width//2] = route
    houses = []
    for i in range(params.get("maisons", 6)):
        y = 3 + i*2
        side = -1 if i%2==0 else 1
        x = width//2 + side*3
        map_data[y][x] = maison
        houses.append((x,y))
    if params.get("centre_pokemon"):
        map_data[height//2][width//2] = centre
    if params.get("boutique"):
        map_data[height//2+2][width//2] = boutique
    pnjs = []
    for i in range(params.get("pnj", 8)):
        y = random.randint(1, height-2)
        x = random.choice([width//2, width//2+3, width//2-3])
        pnjs.append((x,y))
    return {
        "map_data": map_data,
        "houses": houses,
        "centre": (width//2, height//2) if params.get("centre_pokemon") else None,
        "boutique": (width//2, height//2+2) if params.get("boutique") else None,
        "pnjs": pnjs
    }