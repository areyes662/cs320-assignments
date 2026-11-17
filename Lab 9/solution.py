import random
from util import cost


def _unpack(path):
    depot = path[0]
    middle = path.index(depot, 1)
    cities = list(path[1:middle]) + list(path[middle + 1:-1])
    return depot, cities, middle - 1

def _make_path(depot, cities, split):
    return tuple([depot] + cities[:split] + [depot] + cities[split:] + [depot])

def _choose_split(depot, cities, distances):
    best_split = 1
    best_score = float('inf')

    for split in range(1, len(cities)):
        path = _make_path(depot, cities, split)
        score = cost(path, distances)
        if score < best_score:
            best_score = score
            best_split = split

    return _make_path(depot, cities, best_split)

def _pick_parent(population, distances):
    choices = random.sample(population, min(3, len(population)))
    return min(choices, key=lambda path: cost(path, distances))