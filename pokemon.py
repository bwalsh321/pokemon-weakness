weakness = {
    "dragon": ["dragon", "ice","fairy"],
    "fairy": ["steel", "poison"],
    "bug": ["fire", "flying", 'rock'],
    "dark": ["bug", "fairy", "fighting"],
    "electric": ["ground"],
    "fighting": ["fairy", "flying", "psychic"],
    "fire": ["ground", "rock", "water"],
    "flying": ["electric", "ice", "rock"],
    "ghost": ["dark", "ghost"],
    "grass": ["bug", "fire", "flying", "ice", "poison"],
    "ground": ["grass", "ice", "water"],
    "ice": ["fighting", "fire", "rock", "steel"],
    "normal": ["fighting"],
    "poison": ["ground", "psychic"],
    "psychic": ["bug", "dark", "ghost"],
    "rock": ["fighting", "grass", "ground", "steel", "water"],
    "steel": ["fighting", "fire", "ground"],
    "water": ["electric", "grass"]
}

response = input("Select 1-2 types to find the weakness: ")

response = response.replace(",", " ")

response = response.lower()

user_weakness = response.split()

for t in user_weakness:
    if t not in weakness:
        print(f"{t} is not a type of pokemon. Please try again.")
    else:
        weak_list = ", ".join(weakness[t])
        print(f"{t} is weak to: {weak_list}")