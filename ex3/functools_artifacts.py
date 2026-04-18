import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    """Combine toutes les puissances de sorts selon une opération donnée."""
    if not spells:
        return 0

    # On associe la chaîne de caractères à la vraie fonction du module operator (ou native)
    ops = {"add": operator.add, "multiply": operator.mul, "max": max, "min": min}

    if operation not in ops:
        raise ValueError(f"Unknown operation: {operation}")

    # reduce applique la fonction de proche en proche sur toute la liste
    return functools.reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    """Crée des enchantements pré-configurés en utilisant functools.partial."""
    # partial fige les arguments 'power' et 'element'.
    # La nouvelle fonction n'aura besoin que de 'target'.
    return {
        "fire": functools.partial(base_enchantment, power=50, element="Fire"),
        "ice": functools.partial(base_enchantment, power=50, element="Ice"),
        "lightning": functools.partial(base_enchantment, power=50, element="Lightning"),
    }


# Le décorateur lru_cache mémorise les résultats pour éviter de refaire les calculs
@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Calcule le n-ième nombre de Fibonacci en utilisant le cache."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    """Crée un système qui réagit différemment selon le type d'argument reçu."""

    # On crée la fonction de base qui gérera les types inconnus
    @functools.singledispatch
    def dispatch(arg: Any) -> str:
        return "Unknown spell type"

    # On enregistre un comportement spécifique si l'argument est un entier (int)
    @dispatch.register(int)
    def _(arg: int) -> str:
        return f"{arg} damage"

    # Comportement spécifique si c'est une chaîne de caractères (str)
    @dispatch.register(str)
    def _(arg: str) -> str:
        return arg

    # Comportement spécifique si c'est une liste (list)
    @dispatch.register(list)
    def _(arg: list) -> str:
        return f"{len(arg)} spells"

    return dispatch


# --- Bloc d'exécution pour tester la conformité avec le sujet ---
if __name__ == "__main__":
    print("Testing spell reducer...")
    powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    # Bonus : tu peux voir que le cache a été utilisé !
    # print(memoized_fibonacci.cache_info())

    print("\nTesting spell dispatcher...")
    cast_spell = spell_dispatcher()
    print(f"Damage spell: {cast_spell(42)}")
    print(f"Enchantment: {cast_spell('fireball')}")
    print(f"Multi-cast: {cast_spell(['heal', 'shield', 'fireball'])}")
    print(cast_spell({"type": "unknown"}))
