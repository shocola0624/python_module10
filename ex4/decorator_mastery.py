#!/usr/bin/env python3

from typing import Any
import functools
from time import time, sleep


def spell_timer(func: callable) -> callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}")
        start = time()
        result = func(*args, **kwargs)
        end = time()
        print(f"Spell completed in {end - start:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func: callable) -> callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            if kwargs.get("power"):
                power = kwargs.get("power")
            else:
                power = next((i for i in args if isinstance(i, int)), None)
            if power and power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable) -> callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for i in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                    break
                except Exception:
                    print("Spell failed, retrying... "
                          f"(attempt {i}/{max_attempts})")
                    if i == max_attempts:
                        return (
                            "Spell casting failed after "
                            f"{max_attempts} attempts"
                        )
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        if not name.replace(" ", "a").isalpha():
            return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    # spell timer
    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        sleep(0.101)
        return "Fireball cast!"

    result = fireball()
    print("Result:", result)
    print()

    # power validator
    print("Testing power validator...")

    @power_validator(3)
    def magic(power: int, element: str, target: str) -> str:
        return f"{element} sword hits {target} ({power} damage)"

    print(magic(power=4, element="fire", target="dragon"))
    print(magic(power=2, element="fire", target="dragon"))
    print()

    # retry spell
    print("Testing retry spell...")

    @retry_spell(3)
    def error_func() -> None:
        raise ValueError

    print(error_func())
    print()

    # MageGuild
    print("Testing MageGuild...")
    Guild = MageGuild()
    print(Guild.validate_mage_name("ABC"))
    print(Guild.validate_mage_name("42 tokyo"))
    print(Guild.cast_spell("Lightning", 15))
    print(Guild.cast_spell("Lightning", 9))
