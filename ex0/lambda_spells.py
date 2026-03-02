#!/usr/bin/env python3

from typing import Any, Dict, List


def artifact_sorter(artifacts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    try:
        return list(
            sorted(artifacts, key=lambda d: d.get("power"), reverse=True)
        )
    # AttributeError: 'artifacts' contains non-dict values
    except AttributeError:
        return list()


def power_filter(
    mages: List[Dict[str, Any]], min_power: int
) -> List[Dict[str, Any]]:
    try:
        return list(
            filter(lambda d: d.get("power") >= min_power, mages.copy())
        )
    # AttributeError: 'mages' contains non-dict values
    # TypeError: d.get("power") is not int
    except (AttributeError, TypeError):
        return list()


def spell_transformer(spells: List[str]) -> List[str]:
    try:
        return list(map(lambda d: "* " + d + " *", spells))
    # TypeError: 'spells' contains non-str values
    except TypeError:
        return list()


def mage_stats(mages: List[Dict[str, Any]]) -> Dict[str, int]:
    try:
        max_power = max(mages, key=lambda d: d.get("power"))
        min_power = min(mages, key=lambda d: d.get("power"))
        avg_power = sum((i.get("power") for i in mages)) / len(mages)
        return {
            "max_power": max_power,
            "min_power": min_power,
            "avg_power": avg_power
        }
    # AttributeError: 'mages' contains non-dict values
    # TypeError: d.get("power") is not int
    # ZeroDivisionError: mages has no elements
    except (AttributeError, TypeError, ZeroDivisionError):
        return dict()


if __name__ == "__main__":
    print("Testing artifact sorter...")
    artifacts = [
        {"name": "Fire Staff", "power": 92, "type": "weapon"},
        {"name": "Crystal Orb", "power": 85, "type": "item"}
    ]
    res = artifact_sorter(artifacts)
    if res[0].get("name") == "Fire Staff":
        print("Fire Staff (92 power) comes before Crystal Orb (85 power)")
    print()

    print("Testing spell transformer...")
    spells = ["fireball", "heal", "shield"]
    for i in spell_transformer(spells):
        print(i, end=" ")
    print()
