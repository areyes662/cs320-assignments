import random
from util import cost


def _unpack(path):
    depot = path[0]
    middle = path.index(depot, 1)
    cities = list(path[1:middle]) + list(path[middle + 1:-1])
    return depot, cities, middle - 1


def _make_path(depot, cities, split):
    return tuple([depot] + cities[:split] + [depot] + cities[split:] + [depot])