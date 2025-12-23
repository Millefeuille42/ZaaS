import random
import re

_NOISES = [
    " ",
    "_",
    "...",
    "[...]",
    "***",
]


def do_something(data: str) -> str:
    return re.sub(r'[a-zA-Z]+', lambda match: random.choice(_NOISES), data)
