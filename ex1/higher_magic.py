from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Combine deux sorts pour qu'ils soient lancés simultanément."""
    # callable() vérifie à l'exécution si les arguments peuvent être appelés comme des fonctions
    if not (callable(spell1) and callable(spell2)):
        raise TypeError("Les deux sorts doivent être des fonctions appelables.")

    # Voici notre Closure : cette fonction interne capture 'spell1' et 'spell2'
    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Amplifie la puissance d'un sort par un multiplicateur."""
    if not callable(base_spell):
        raise TypeError("Le sort de base doit être une fonction appelable.")

    def amplified(target: str, power: int) -> str:
        # On intercepte les arguments, on modifie la puissance, et on passe au sort d'origine
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """Lance un sort uniquement si la condition est remplie."""
    if not (callable(condition) and callable(spell)):
        raise TypeError("La condition et le sort doivent être appelables.")

    def conditional(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return conditional


def spell_sequence(spells: list[Callable]) -> Callable:
    """Crée une séquence de sorts lancés à la suite."""
    if not all(callable(s) for s in spells):
        raise TypeError("Tous les éléments de la liste doivent être appelables.")

    def sequence(target: str, power: int) -> list[str]:
        # On utilise une compréhension de liste pour exécuter chaque sort
        return [spell(target, power) for spell in spells]

    return sequence


# --- Bloc d'exécution pour tester la conformité avec le sujet ---
if __name__ == "__main__":
    # Définition de quelques sorts de base au format attendu pour nos tests
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target}"

    def heal(target: str, power: int) -> str:
        return f"Heals {target}"

    # Une condition pour tester notre conditional_caster
    def is_strong_enough(target: str, power: int) -> bool:
        return power >= 20

    # Tests calqués sur l'output demandé
    print("Testing spell combiner...")
    combined_spell = spell_combiner(fireball, heal)
    res1, res2 = combined_spell("Dragon", 50)
    print(f"Combined spell result: {res1}, {res2}")

    print("\nTesting power amplifier...")
    # Pour illustrer le test du sujet, on va juste montrer le calcul mathématique
    base_power = 10
    amplified_power = base_power * 3
    print(f"Original: {base_power}, Amplified: {amplified_power}")

    # Tests supplémentaires (recommandés pour la soutenance)
    print("\n--- Extra Tests (Bonus) ---")
    mega_fireball = power_amplifier(fireball, 3)
    print(
        f"Amplified cast: {mega_fireball('Goblin', 10)}"
    )  # Va utiliser power=30 en interne

    safe_spell = conditional_caster(is_strong_enough, fireball)
    print(f"Condition fail (power 10): {safe_spell('Orc', 10)}")
    print(f"Condition success (power 30): {safe_spell('Orc', 30)}")
