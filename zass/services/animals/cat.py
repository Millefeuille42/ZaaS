import random
import re

_NOISES = ["meow", "maou", "miaou", "rouaw", "purr", "hiss"]


def meow(data: str) -> str:
    return re.sub(r'[a-zA-Z]+', lambda match: random.choice(_NOISES), data)
