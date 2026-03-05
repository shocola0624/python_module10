#!/usr/bin/env python3

def spell_combiner(
    spell1: callable,
    spell2: callable
) -> callable:
    return lambda *args, **kwargs: (
        spell1(*args, **kwargs), spell2(*args, **kwargs)
    )


def power_amplifier(
    base_spell: callable,
    multiplier: int
) -> callable:
    return lambda: base_spell() * multiplier


def conditional_caster(
    condition: callable,
    spell: callable
) -> callable:
    return (
        lambda *a, **kw: spell(*a, **kw) if condition(*a, **kw)
        else "Spell fizzled"
    )


def spell_sequence(spells: list[callable]) -> callable:
    return lambda *args, **kwargs: [f(*args, **kwargs) for f in spells]


if __name__ == "__main__":
    # spell combiner
    print("Testing spell combiner...")

    def fireball(target: str) -> str:
        return f"Fireball hits {target}"

    def heal(target: str) -> str:
        return f"Heals {target}"

    combined = spell_combiner(fireball, heal)
    print("Combined spell result:", combined("Dragon"))
    print()

    # power amplifier
    print("Testing power amplifier...")

    def fireball() -> int:
        return 10

    mega_fireball = power_amplifier(fireball, 3)
    ori = fireball()
    amp = mega_fireball()
    print(f"Original: {ori}, Amplified: {amp}")
    print()

    # conditional caster
    print("Testing conditional caster...")

    def condition(x: str) -> bool:
        if x:
            return True
        else:
            return False

    conditional = conditional_caster(condition, heal)
    print("Conditional caster result:", conditional("Dragon"))
    print("Conditional caster result:", conditional(""))
    print()

    # spell sequence
    print("Testing spell sequence...")
    funcs = [lambda *args: f"arg: {args}" for _ in range(3)]
    print(spell_sequence(funcs)(1, 2, 3))
