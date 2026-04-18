from collections.abc import Callable
from typing import Any, Union


def mage_counter() -> Callable:
    """Crée un compteur isolé qui retient son état entre chaque appel."""
    count = 0

    def counter() -> int:
        # nonlocal permet de modifier la variable 'count' de la fonction parente
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    """Crée un accumulateur de puissance partant d'une valeur de base."""
    total_power = initial_power

    def add_power(amount: int) -> int:
        nonlocal total_power
        total_power += amount
        return total_power

    return add_power


def enchantment_factory(enchantment_type: str) -> Callable:
    """Crée une fonction d'enchantement spécialisée."""

    # Ici, pas besoin de nonlocal car on ne modifie pas enchantment_type, on le lit juste
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return enchant


def memory_vault() -> dict[str, Callable]:
    """Crée un système de stockage privé accessible uniquement via store et recall."""
    # Le dictionnaire vault est protégé dans la portée de memory_vault
    vault: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        vault[key] = value

    # Utilisation de Union plutôt que | pour une compatibilité de typage stricte
    def recall(key: str) -> Union[Any, str]:
        return vault.get(key, "Memory not found")

    return {"store": store, "recall": recall}


# --- Bloc d'exécution pour tester la conformité avec le sujet ---
if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")

    print("\nTesting enchantment factory...")
    fire_enchant = enchantment_factory("Flaming")
    ice_enchant = enchantment_factory("Frozen")
    print(fire_enchant("Sword"))
    print(ice_enchant("Shield"))

    print("\nTesting memory vault...")
    vault_controls = memory_vault()
    vault_controls["store"]("secret", 42)
    print(f"Recall 'secret': {vault_controls['recall']('secret')}")
    print(f"Recall 'unknown': {vault_controls['recall']('unknown')}")
