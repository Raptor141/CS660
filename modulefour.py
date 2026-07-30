from pathlib import Path
import json
from functools import reduce
from typing import Any, Callable, Iterable


def load_catalog(filename: str) -> dict:
    """
    Load and validate the JSON catalog file.

    Raises:
        FileNotFoundError: If the file cannot be found.
        json.JSONDecodeError: If the file does not contain valid JSON.
        ValueError: If the top-level JSON value is not a dictionary.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("The catalog must contain a JSON object.")

        return data

    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
        raise
    except json.JSONDecodeError as error:
        print(f"Error: '{filename}' contains invalid JSON: {error}")
        raise
    except OSError as error:
        print(f"Error reading '{filename}': {error}")
        raise


def recursive_factorial(number: int) -> int:
    """
    Calculate a factorial recursively while handling invalid input.
    """
    try:
        if isinstance(number, bool) or not isinstance(number, int):
            raise TypeError("Factorial input must be an integer.")

        if number < 0:
            raise ValueError("Factorial input cannot be negative.")

        if number in (0, 1):
            return 1

        return number * recursive_factorial(number - 1)

    except RecursionError as error:
        raise RecursionError(
            "The input is too large for the recursive factorial function."
        ) from error


def get_nested_value(data: Any, path: list[Any]) -> Any:
    """
    Recursively follow a path through nested dictionaries and lists.
    """
    if not path:
        return data

    current_key = path[0]
    remaining_path = path[1:]

    try:
        if isinstance(data, dict):
            if not isinstance(current_key, str):
                raise TypeError(
                    f"Dictionary keys must be strings, but received {current_key!r}."
                )

            next_value = data[current_key]

        elif isinstance(data, list):
            if not isinstance(current_key, int):
                raise TypeError(
                    f"List indexes must be integers, but received {current_key!r}."
                )

            next_value = data[current_key]

        else:
            raise TypeError(
                f"Cannot continue through value {data!r}; "
                "a dictionary or list was expected."
            )

    except KeyError as error:
        raise KeyError(
            f"Missing key in nested path: {current_key!r}"
        ) from error

    except IndexError as error:
        raise IndexError(
            f"List index {current_key} is outside the valid range."
        ) from error

    return get_nested_value(next_value, remaining_path)


def find_leaf_values(
    data: Any,
    current_path: str = "root",
) -> list[tuple[str, Any]]:
    """
    Recursively navigate nested dictionaries and lists and return all
    innermost leaf values together with their paths.
    """
    try:
        if isinstance(data, dict):
            leaves = []

            for key, value in data.items():
                child_path = f"{current_path}.{key}"
                leaves.extend(find_leaf_values(value, child_path))

            return leaves

        if isinstance(data, list):
            leaves = []

            for index, value in enumerate(data):
                child_path = f"{current_path}[{index}]"
                leaves.extend(find_leaf_values(value, child_path))

            return leaves

        return [(current_path, data)]

    except AttributeError as error:
        raise TypeError("Invalid structured data was supplied.") from error

    except RecursionError as error:
        raise RecursionError(
            "The nested data is too deep to process recursively."
        ) from error


def apply_to_items(
    items: Iterable[dict],
    operation: Callable[[dict], Any],
) -> list[Any]:
    """
    Apply a supplied function to every dictionary in an iterable.
    """
    if not callable(operation):
        raise TypeError("The operation argument must be callable.")

    try:
        return list(map(operation, items))

    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(
            f"Could not process the supplied data: {error}"
        ) from error


def collect_planets(catalog: dict) -> list[dict]:
    """
    Gather planets stored inside galaxies and exoplanet systems.
    """
    try:
        astronomical_catalog = catalog["astronomical_catalog"]

        galaxy_planets = [
            planet
            for galaxy in astronomical_catalog.get("galaxies", [])
            for system in galaxy.get("star_systems", [])
            for planet in system.get("planets", [])
        ]

        exoplanets = [
            planet
            for system in astronomical_catalog.get("exoplanet_systems", [])
            for planet in system.get("planets", [])
        ]

        return galaxy_planets + exoplanets

    except (KeyError, TypeError) as error:
        raise ValueError(
            "The catalog does not contain the expected astronomical structure."
        ) from error


def main() -> None:
    try:
        script_folder = Path(__file__).resolve().parent
        catalog_path = script_folder / "catalog.json"
        catalog = load_catalog(str(catalog_path))

        print("PART ONE: RECURSION WITH EXCEPTION HANDLING")
        print("-" * 55)

        try:
            print(f"Factorial of 5: {recursive_factorial(5)}")
            print(f"Factorial of -2: {recursive_factorial(-2)}")

        except (TypeError, ValueError, RecursionError) as error:
            print(f"Factorial error handled: {error}")

        planet_name_path = [
            "astronomical_catalog",
            "galaxies",
            0,
            "star_systems",
            0,
            "planets",
            0,
            "name",
        ]

        try:
            planet_name = get_nested_value(catalog, planet_name_path)
            print(f"\nNested value found: {planet_name}")

            invalid_path = [
                "astronomical_catalog",
                "galaxies",
                99,
                "name",
            ]
            get_nested_value(catalog, invalid_path)

        except (KeyError, IndexError, TypeError) as error:
            print(f"Nested-data error handled: {error}")

        leaf_values = find_leaf_values(catalog)

        print(f"\nTotal innermost leaf values: {len(leaf_values)}")
        print("First 20 leaf values:")

        for path, value in leaf_values[:20]:
            print(f"{path} = {value}")

        print("\nPART TWO: FUNCTIONAL CONSTRUCTS")
        print("-" * 55)

        planets = collect_planets(catalog)

        planet_names_uppercase = list(
            map(lambda planet: planet["name"].upper(), planets)
        )

        print("Planet names converted to uppercase with a lambda:")

        for name in planet_names_uppercase:
            print(name)

        habitable_planets = list(
            filter(
                lambda planet: planet.get("habitable_zone") is True,
                planets,
            )
        )

        print("\nHabitable-zone planets found with filter:")

        for planet in habitable_planets:
            print(planet["name"])

        orbital_period_labels = apply_to_items(
            planets,
            lambda planet: (
                f'{planet["name"]}: '
                f'{planet["orbital_period_days"]} days'
            ),
        )

        print("\nOrbital periods processed by apply_to_items:")

        for label in orbital_period_labels:
            print(label)

        total_planet_mass = reduce(
            lambda total, planet: (
                total + planet.get("mass_earth_masses", 0)
            ),
            planets,
            0.0,
        )

        print(
            "\nCombined mass of catalog planets: "
            f"{total_planet_mass:.3f} Earth masses"
        )

    except (FileNotFoundError, json.JSONDecodeError, ValueError) as error:
        print(f"\nProgram stopped safely: {error}")


if __name__ == "__main__":
    main()