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
        nonlocal memory
        memory.update({key: value})

    def recall(key: str) -> Any | str:
        try:
            return memory[key]
        except KeyError:
            return "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter = mage_counter()
    for i in range(1, 4):
        print(f"Call{i}:", counter())
    print()

    print("Testing enchantment factory...")
    flaming_factory = enchantment_factory("Flaming")
    frozen_factory = enchantment_factory("Frozen")
    print(flaming_factory("Sword"))
    print(frozen_factory("Shield"))
