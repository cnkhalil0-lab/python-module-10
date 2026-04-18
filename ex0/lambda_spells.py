def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    """Trie les artefacts par puissance (power) décroissante."""
    # Le paramètre key prend une fonction lambda qui extrait la valeur 'power'
    return sorted(artifacts, key=lambda a: a.get("power", 0), reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    """Filtre les mages pour ne garder que ceux ayant une puissance >= min_power."""
    # filter renvoie un itérateur, on le convertit donc en liste
    return list(filter(lambda m: m.get("power", 0) >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    """Transforme une liste de sorts en y ajoutant des étoiles aux extrémités."""
    # map applique la lambda à chaque élément de la liste
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    """Calcule les statistiques de puissance d'une liste de mages."""
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}

    # On extrait toutes les puissances dans une liste pour éviter de boucler plusieurs fois
    powers = list(map(lambda m: m.get("power", 0), mages))

    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": round(sum(powers) / len(powers), 2),
    }


# --- Bloc d'exécution pour tester la conformité avec le sujet ---
if __name__ == "__main__":
    artifacts_data = [
        {"name": "Crystal Orb", "power": 85, "type": "Orb"},
        {"name": "Fire Staff", "power": 92, "type": "Staff"},
    ]

    spells_data = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts_data)
    print(
        f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} power) comes before {sorted_artifacts[1]['name']} ({sorted_artifacts[1]['power']} power)"
    )

    print("\nTesting spell transformer...")
    # On affiche la liste transformée sous forme de chaîne de caractères espacée
    print(" ".join(spell_transformer(spells_data)))
