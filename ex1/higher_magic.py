#!/usr/bin/env python3

from typing import Tuple, Callable


def spell_combiner(
    spell1: Callable[str, str],
    spell2: Callable[str, str]
) -> Callable[str, Tuple[str, str]]:
    try:
        return lambda d: (spell1(d), spell2(d))
    except TypeError:
        return lambda: tuple()


def power_amplifier(
    base_spell: Callable[[], int],
    multiplier: int
) -> Callable[[], int]:
    try:
        return lambda: base_spell() * multiplier
    except TypeError:
        return lambda: 0


def conditional_caster(condition: callable, spell: callable) -> callable:
    try:
        if condition():
            return spell
    except TypeError:
        pass
    return "Spell fizzled"


def spell_sequence(spells: list[callable]) -> callable:
    try:
        return lambda d: [f(d) for d in spells]
    except TypeError:
        return lambda: list()


if __name__ == "__main__":
    print("Testing spell combiner...")
    def fireball(target: str) -> str:
        return f"Fireball hits {target}"
    def heal(target: str) -> str:
        return f"Heals {target}"
    combined = spell_combiner(fireball, heal)
    print("Combined spell result:", combined("Dragon"))
    print()

    print("Testing power amplifier...")
    def fireball() -> int:
        return 10
    mega_fireball = power_amplifier(fireball, 3)
    ori = fireball()
    amp = mega_fireball()
    print(f"Original: {ori}, Amplified: {amp}")
