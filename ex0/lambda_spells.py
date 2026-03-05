#!/usr/bin/env python3

def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    try:
        return list(
            sorted(artifacts, key=lambda d: d.get("power"), reverse=True)
        )
    # TypeError: d.get("power") is not int
    except TypeError:
        return list()


def power_filter(
    mages: list[dict],
    min_power: int
) -> list[dict]:
    try:
        return list(
            filter(lambda d: d.get("power") >= min_power, mages.copy())
        )
    # TypeError: d.get("power") is not int
    except TypeError:
        return list()


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda d: "* " + d + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    try:
        max_power = max(mages, key=lambda d: d.get("power"))
        min_power = min(mages, key=lambda d: d.get("power"))
        avg_power = sum((i.get("power") for i in mages)) / len(mages)
        return {
            "max_power": max_power.get("power"),
            "min_power": min_power.get("power"),
            "avg_power": avg_power
        }
    # TypeError: d.get("power") is not int
    # ZeroDivisionError: mages has no elements
    except (TypeError, ZeroDivisionError):
        return dict()


if __name__ == "__main__":
    # artifact sorter
    print("Testing artifact sorter...")
    artifacts = [
        {"name": "Fire Staff", "power": 92, "type": "weapon"},
        {"name": "Crystal Orb", "power": 85, "type": "item"}
    ]
    res = artifact_sorter(artifacts)
    print(res)
    if res[0].get("name") == "Fire Staff":
        print("Fire Staff (92 power) comes before Crystal Orb (85 power)")
    print()

    # power filter
    print("Testing power filter...")
    mages = [{"power": 11}, {"power": 3}, {"power": 4}]
    print("Input list:", mages)
    print("Result:", power_filter(mages, 4))
    print()

    # spell transformer
    print("Testing spell transformer...")
    spells = ["fireball", "heal", "shield"]
    for i in spell_transformer(spells):
        print(i, end=" ")
    print("\n")

    # mage stats
    print("Testing mage stats...")
    print("Input list:", mages)
    print("Result:", mage_stats(mages))
