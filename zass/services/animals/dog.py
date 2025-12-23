import random
import re

_NOISES = ["woof", "waf", "ouaf", "grrr", "howl", "bark", "wuff"]


def bark(data: str) -> str:
    return re.sub(r'[a-zA-Z]+', lambda match: random.choice(_NOISES), data)
