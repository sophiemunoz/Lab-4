from itertools import combinations

# Inventario de objetos
items = [
    {"name": "rifle", "cod": "r", "size": 3, "points": 25},
    {"name": "pistol", "cod": "p", "size": 2, "points": 15},
    {"name": "ammo", "cod": "a", "size": 2, "points": 15},
    {"name": "medkit", "cod": "m", "size": 2, "points": 20},
    {"name": "inhaler", "cod": "i", "size": 1, "points": 5},
    {"name": "knife", "cod": "k", "size": 1, "points": 15},
    {"name": "axe", "cod": "x", "size": 3, "points": 20},
    {"name": "talisman", "cod": "t", "size": 1, "points": 25},
    {"name": "flask", "cod": "f", "size": 1, "points": 15},
    {"name": "antidot", "cod": "d", "size": 1, "points": 10},  # obligatorio
    {"name": "supplies", "cod": "s", "size": 2, "points": 20},
    {"name": "crossbow", "cod": "c", "size": 2, "points": 20},
]

# Parámetros
total_cells = 8  # 2x4
initial_points = 20
mandatory_cod = "d"

valid_combos = []

# Generar todas las combinaciones
for r in range(1, len(items)+1):
    for combo in combinations(items, r):
        size_sum = sum(item["size"] for item in combo)
        if size_sum != total_cells:
            continue
        cods = [item["cod"] for item in combo]
        if mandatory_cod not in cods:
            continue
        gain = sum(item["points"] for item in combo)
        lose = sum(item["points"] for item in items if item not in combo)
        final_score = initial_points + gain - lose
        if final_score > 0:
            # Guardar combinación y su puntaje
            valid_combos.append((combo, final_score))

# Mostrar resultados
if valid_combos:
    print(f"Se encontraron {len(valid_combos)} combinaciones válidas:\n")
    for idx, (combo, score) in enumerate(valid_combos, 1):
        print(f"Combinación {idx}: Puntaje final = {score}")
        temp = []
        for item in combo:
            temp.extend([item["cod"]]*item["size"])
        # Mostrar en 2x4
        for i in range(0, total_cells, 4):
            print(temp[i:i+4])
        print()
else:
    print("No se encontraron combinaciones válidas.")

# Con 7 celdas
total_cells = 7  # 2x4
initial_points = 20
mandatory_cod = "d"

valid_combos = []

# Generar todas las combinaciones
for r in range(1, len(items)+1):
    for combo in combinations(items, r):
        size_sum = sum(item["size"] for item in combo)
        if size_sum != total_cells:
            continue
        cods = [item["cod"] for item in combo]
        if mandatory_cod not in cods:
            continue
        gain = sum(item["points"] for item in combo)
        lose = sum(item["points"] for item in items if item not in combo)
        final_score = initial_points + gain - lose
        if final_score > 0:
            # Guardar combinación y su puntaje
            valid_combos.append((combo, final_score))

# Mostrar resultados
if valid_combos:
    print(f"Se encontraron {len(valid_combos)} combinaciones válidas:\n")
    for idx, (combo, score) in enumerate(valid_combos, 1):
        print(f"Combinación {idx}: Puntaje final = {score}")
        temp = []
        for item in combo:
            temp.extend([item["cod"]]*item["size"])
        # Mostrar en 2x4
        for i in range(0, total_cells, 4):
            print(temp[i:i+4])
        print()
else:
    print("No se encontraron combinaciones válidas.")
