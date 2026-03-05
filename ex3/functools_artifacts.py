#!/usr/bin/env python3

from typing import Any
import functools


def spell_reducer(spells: list[int], operation: str) -> int:
    from operator import add, mul
    operations = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min
    }
    func = operations.get(operation)
    if func:
        return functools.reduce(func, spells)
    else:
        return 0


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    fire = functools.partial(base_enchantment, power=50, element="fire")
    ice = functools.partial(base_enchantment, power=50, element="ice")
    light = functools.partial(base_enchantment, power=50, element="lightning")
    return {
        "fire_enchant": fire,
        "ice_enchant": ice,
        "lightning_enchant": light
    }


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    @functools.singledispatch
    def dispatcher(x: Any) -> str:
        return "Unknown input type!"

    @dispatcher.register
    def _(x: int) -> dict[str, Any]:
        return f"damaged {x}"

    @dispatcher.register
    def _(x: str) -> str:
        return f"enchant {x}"

    @dispatcher.register
    def _(x: list) -> str:
        return "cast " + " ".join(str(i) for i in x)
    return dispatcher


if __name__ == "__main__":
    # spell reducer
    print("Testing spell reducer...")
    sample_list = [10, 20, 30, 40]
    print("Sum:", spell_reducer(sample_list, "add"))
    print("Product:", spell_reducer(sample_list, "multiply"))
    print("Max:", spell_reducer(sample_list, "max"))
    print()

    # partial enchanter
    print("Testing partial enchanter...")

    def magic(power: int, element: str, target: str) -> str:
        return f"{element} sword hits {target} ({power} damage)"

    enhanced = partial_enchanter(magic)
    print(enhanced["fire_enchant"](target="dragon"))
    print()

    # memoized fibonacci
    print("Testing memoized fibonacci...")
    print("Fib(10):", memoized_fibonacci(10))
    print("Fib(15):", memoized_fibonacci(15))
    print()

    # spell dispatcher
    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(5))
    print(dispatcher(["fireball", "lightning"]))
