from collections.abc import Callable, Sequence

from zass.services.animals import cat, dog, giraffe

ANIMALS: dict[str, Callable[[str], str]] = {
    "cat": cat.meow,
    "dog": dog.bark,
    "giraffe": giraffe.do_something,
}


def is_valid_animal(name: str) -> bool:
    return name in ANIMALS


def list_animals(offset: int, limit: int = -1) -> Sequence[str]:
    safe_limit = limit
    if limit < 0:
        safe_limit = None
    if offset < 0:
        offset = 0

    return list(ANIMALS.keys())[offset : offset + safe_limit if safe_limit else None]


def run_animal(animal: str, data: str) -> str:
    return ANIMALS[animal](data)
