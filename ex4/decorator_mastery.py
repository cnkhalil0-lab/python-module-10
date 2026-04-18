import time
import functools
from collections.abc import Callable


def spell_timer(func: Callable) -> Callable:
    """Décorateur qui mesure le temps d'exécution d'un sort."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start_time = time.time()

        # On exécute la fonction originale
        result = func(*args, **kwargs)

        end_time = time.time()
        print(f"Spell completed in {end_time - start_time:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    """Usine à décorateur pour valider la puissance d'un sort."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Astuce : On cherche 'power' dans les kwargs, sinon on cherche
            # le premier argument entier (int) dans les args positionnels.
            # Cela permet au décorateur de marcher sur une fonction standalone(power, ...)
            # OU sur une méthode de classe (self, spell_name, power).
            power = kwargs.get("power")
            if power is None:
                for arg in args:
                    if isinstance(arg, int):
                        power = arg
                        break

            # Si on n'a pas trouvé de puissance, on assume 0
            if power is None:
                power = 0

            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """Décorateur qui relance un sort en cas d'échec (Exception)."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        f"Spell failed, retrying... (attempt {attempt}/{max_attempts})"
                    )
                    if attempt == max_attempts:
                        return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:
    """Guilde des mages démontrant l'usage des méthodes statiques et des décorateurs."""

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Vérifie si le nom est valide (>= 3 chars, que des lettres/espaces)."""
        if len(name) < 3:
            return False
        # all() vérifie que la condition est vraie pour chaque caractère
        return all(c.isalpha() or c.isspace() for c in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """Lance un sort au nom de la guilde, protégé par le validateur de puissance."""
        return f"Successfully cast {spell_name} with {power} power"


# --- Bloc d'exécution pour tester la conformité avec le sujet ---
if __name__ == "__main__":

    # --- Test 1: Spell Timer ---
    print("Testing spell timer...")

    @spell_timer
    def fireball():
        time.sleep(0.101)  # Simule le temps de cast
        return "Fireball cast!"

    result = fireball()
    print(f"Result: {result}")

    # --- Test 2: Retry Spell ---
    print("\nTesting retrying spell...")

    @retry_spell(max_attempts=3)
    def unstable_spell():
        raise ValueError("Boom!")

    print(unstable_spell())

    # --- Test 3: MageGuild ---
    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf the White"))  # True
    print(MageGuild.validate_mage_name("A1"))  # False

    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))  # Succès
    print(guild.cast_spell("Spark", 5))  # Échec
