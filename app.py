import json


with open("./pokedex.json", encoding="utf8") as pokedex_file:
    pokemon_data = json.load(pokedex_file)

with open("./moves.json", encoding="utf8") as moves_file:
    moves_data = json.load(moves_file)


def get_name(pokemon, language="english"):
    name = pokemon.get("name", "Unknown")
    if isinstance(name, dict):
        return name.get(language, name.get("english", "Unknown"))
    return name


def get_types(pokemon):
    types = pokemon.get("type", pokemon.get("types", []))
    return [types] if isinstance(types, str) else types


def pokemon_names(language):
    for pokemon in pokemon_data:
        print(get_name(pokemon, language))


def find_by_type(search_type, language):
    matches = [pokemon for pokemon in pokemon_data
               if search_type.lower() in [str(kind).lower() for kind in get_types(pokemon)]]
    if matches:
        for pokemon in matches:
            print(get_name(pokemon, language))
    else:
        print("No Pokemon found with that type.")


def find_by_name(search_name, language):
    matches = [pokemon for pokemon in pokemon_data
               if search_name.lower() in str(get_name(pokemon, "english")).lower()]
    if matches:
        for pokemon in matches:
            print(get_name(pokemon, language))
    else:
        print("No Pokemon found with that name.")


def collect_moves(value):
    """Return move records from either a list or a nested JSON object."""
    if isinstance(value, list):
        result = []
        for item in value:
            result.extend(collect_moves(item))
        return result
    if isinstance(value, dict):
        if "type" in value:
            return [value]
        result = []
        for item in value.values():
            result.extend(collect_moves(item))
        return result
    return []


def show_type_moves(search_name):
    pokemon = next((item for item in pokemon_data
                    if search_name.lower() in str(get_name(item, "english")).lower()), None)
    if pokemon is None:
        print("No Pokemon found with that name.")
        return

    types = {str(kind).lower() for kind in get_types(pokemon)}
    matching_moves = []
    for move in collect_moves(moves_data):
        move_type = move.get("type", "")
        if str(move_type).lower() in types:
            move_name = move.get("ename", move.get("name", move.get("english", "Unknown")))
            matching_moves.append(move_name)

    print(f"Moves matching {get_name(pokemon)}'s type(s):")
    if matching_moves:
        for move_name in matching_moves:
            print(move_name)
    else:
        print("No matching moves found.")


language = input("Language (english, japanese, chinese, french): ").strip().lower() or "english"

while True:
    print("\n1. List all Pokemon")
    print("2. Search by type")
    print("3. Search by name")
    print("4. Show moves by Pokemon type")
    print("5. Quit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        pokemon_names(language)
    elif choice == "2":
        find_by_type(input("Pokemon type: ").strip(), language)
    elif choice == "3":
        find_by_name(input("Pokemon name: ").strip(), language)
    elif choice == "4":
        show_type_moves(input("Pokemon name: ").strip())
    elif choice == "5":
        break
    else:
        print("Please choose a number from 1 to 5.")


