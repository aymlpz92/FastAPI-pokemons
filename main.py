from fastapi import FastAPI, Path, HTTPException
from dataclasses import dataclass, asdict
from typing import Union
import json


# Structure de données : Dictionnaire indexé par pokemon id
with open("pokemons.json", "r") as f:
    pokemons_list = json.load(f)

list_pokemons = {k+1:v for k, v in enumerate(pokemons_list)}

# Sauvegarder les modifications dans le fichier JSON
def save_pokemons():
    with open("pokemons.json", "w") as f:
        json.dump(list(list_pokemons.values()), f, indent=4)
#===========================================================
@dataclass
class Pokemon():
    id: int
    name: str
    types: list[str]
    total: int
    hp: int
    attack: int
    defense: int
    attack_special: int
    defense_special: int
    speed: int
    evolution_id: Union[int, None] = None
#===========================================================

app = FastAPI()


# Obtenir le nombre total de pokemons
@app.get("/total_pokemons")
def get_total_pokemons() -> dict:
    return {"total": len(list_pokemons)}


# Obtenir tous les pokemons
@app.get("/pokemons")
def get_all_pokemons() -> list[Pokemon]:
    res = []
    for id in list_pokemons:
        res.append(Pokemon(**list_pokemons[id]))
    return res


# Obtenir un pokemon à l'aide de son id
@app.get("/pokemon/{id}")
def get_pokemon_by_id(id: int = Path(ge=1)) -> Pokemon:
    if id not in list_pokemons:
        raise HTTPException(status_code=404, detail="Aucun pokemon trouvé")
    
    return Pokemon(**list_pokemons[id])


# Créer un pokemon
@app.post("/pokemon/")
def create_pokemon(pokemon:Pokemon) -> Pokemon:
    if pokemon.id in list_pokemons:
        raise HTTPException(status_code=409, detail=f"Le pokemon {pokemon.id} existe déjà")
    
    list_pokemons[pokemon.id] = asdict(pokemon)
    save_pokemons()
    return pokemon


# Modifier un pokemon
@app.put("/pokemon/{id}")
def update_pokemon(pokemon: Pokemon, id: int = Path(ge=1)) -> Pokemon:
    if id not in list_pokemons:
        raise HTTPException(status_code=404, detail="Aucun pokemon trouvé")

    list_pokemons[id] = asdict(pokemon) 
    save_pokemons()
    return pokemon


# Supprimer un pokemon 
@app.delete("/pokemon/{id}")
def delete_pokemon(id: int = Path(ge=1)) -> Pokemon:
    if id in list_pokemons:
        pokemon = Pokemon(**list_pokemons[id])
        del list_pokemons[id]
        save_pokemons()
        return pokemon
    
    raise HTTPException(status_code=404, detail="Aucun pokemon trouvé")


# Obtenir tous les types
@app.get("/types")
def get_all_types() -> list[str]:
    types = []
    for pokemon in pokemons_list:
        for t in pokemon["types"]:
            if t not in types:
                types.append(t)
    types.sort()
    return types


# Filtrer la recherche des pokemons
@app.get("/pokemons/search/")
def search_pokemons(
    types: Union[str, None] = None,
    evo: Union[str, None] = None,
    totalgt: Union[int, None] = None,
    totallt: Union[int, None] = None,
    sortby: Union[str, None] = None,
    order: Union[str, None] = None,
) -> Union[list[Pokemon], None]:
    
    filtered_list = []
    res = []

    # Filtrer par types
    if types:
        for pokemon in pokemons_list:
            if set(types.split(",")).issubset(pokemon["types"]):
                filtered_list.append(pokemon)

    # Filtrer les évolutions
    if evo:
        tmp = filtered_list if filtered_list else pokemon
        new = []

        for pokemon in tmp:
            if evo == "true" and "evolution_id" in pokemon:
                new.append(pokemon)
            if evo == "false" and "evolution_id" not in pokemon:
                new.append(pokemon)

        filtered_list = new

    # Filtrer sur greater than total
    if totalgt:
        tmp = filtered_list if filtered_list else pokemons_list
        new = []

        for pokemon in tmp:
            if pokemon["total"] > totalgt:
                new.append(pokemon)

        filtered_list = new

    # Filtrer sur less than total
    if totallt:
        tmp = filtered_list if filtered_list else pokemons_list
        new = []

        for pokemon in tmp:
            if pokemon["total"] < totallt:
                new.append(pokemon)

        filtered_list = new


    # Gérer le tri
    if sortby and sortby in ["id", "name", "total"]:
        filtered_list = filtered_list if filtered_list else pokemons_list
        sorting_order = False
        if order == "asc": sorting_order = False
        if order == "desc": sorting_order = True

        filtered_list = sorted(filtered_list, key=lambda d: d[sortby], reverse=sorting_order)

    
    # Réponse
    if filtered_list:
        for pokemon in filtered_list:
            res.append(Pokemon(**pokemon))
        return res
    
    raise HTTPException(status_code=404, detail="Aucun pokemon trouvé")


