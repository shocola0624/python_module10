#!/usr/bin/env python3

from typing import Any


def mage_counter() -> callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> callable:
    total = initial_power

    def accumulator(power: int) -> int:
        nonlocal total
        total += power
        return total

    return accumulator


def enchantment_factory(enchantment_type: str) -> callable:

    def formatter(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return formatter


def memory_vault() -> dict[str, callable]:
    memory = dict()

    def store(key: str, value: Any) -> None:
        memory.update({key: value})

    def recall(key: str) -> Any | str:
        try:
            return memory[key]
        except KeyError:
            return "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    # mage counter
    print("Testing mage counter...")
    counter = mage_counter()
    for i in range(1, 4):
        print(f"Call{i}:", counter())
    print()

    # spell accumulator
    print("Testing spell accumulator...")
    accumulator = spell_accumulator(1)
    print(accumulator(0))  # 1
    print(accumulator(2))  # 3
    print()

    # enchantment factory
    print("Testing enchantment factory...")
    flaming_factory = enchantment_factory("Flaming")
    frozen_factory = enchantment_factory("Frozen")
    print(flaming_factory("Sword"))
    print(frozen_factory("Shield"))
    print()

    # memory vault
    print("Testing memory vault...")
    vault = memory_vault()
    vault["store"]("hello", "world")
    print("'hello':", vault["recall"]("hello"))
    print("Missing key:", vault["recall"]("Missing key"))
    print()
